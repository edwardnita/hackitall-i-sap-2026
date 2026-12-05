"""Isolated integration exercise. Run with Java 25 and the kit's built jar."""
import argparse
from contextlib import contextmanager
from http.client import HTTPConnection, IncompleteRead
from io import BytesIO
import json
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
from urllib.request import Request, urlopen
from urllib.parse import urlsplit

from tools.localkit import KIT, Conn, admin_secret, team_keys
from tools.netem_proxy import Handler, Proxy
from sim.mapgen import generate, to_zip


ROOT = Path(__file__).resolve().parents[1]
HOST = "127.0.0.1"


def free_port():
    with socket.socket() as sock:
        sock.bind((HOST, 0))
        return sock.getsockname()[1]


def wait_until(check, timeout, label):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if result := check():
            return result
        time.sleep(.08)
    raise AssertionError(f"timed out waiting for {label}")


def stop(process, *, group=False):
    if process.poll() is None:
        if group and os.name != "nt":
            os.killpg(process.pid, signal.SIGTERM)
        else:
            process.terminate()
        try:
            process.wait(timeout=8)
        except subprocess.TimeoutExpired:
            if group and os.name != "nt":
                os.killpg(process.pid, signal.SIGKILL)
            else:
                process.kill()
            process.wait(timeout=4)


class Kit:
    def __init__(self, path, java, jar):
        self.path, self.java, self.jar = path, java, jar
        self.port, self.management = free_port(), free_port()
        self.api = Conn(HOST, self.port)
        self.admin = {"X-Admin-Secret": admin_secret()}
        self.keys = dict(list(team_keys().items())[:4])
        self.process = None

    def start(self):
        args = [self.java, "-XX:ActiveProcessorCount=2", "-Xmx384m", "-jar", str(self.jar),
                "--spring.profiles.active=local", f"--server.port={self.port}",
                f"--management.server.port={self.management}",
                "--spring.datasource.url=jdbc:h2:file:./game;DB_CLOSE_ON_EXIT=FALSE"]
        with (self.path / "kit.log").open("ab") as log:
            self.process = subprocess.Popen(args, cwd=self.path, stdout=log, stderr=subprocess.STDOUT)
        def ready():
            if self.process.poll() is not None:
                raise AssertionError("kit stopped during startup")
            connection = HTTPConnection(HOST, self.port, timeout=.6)
            try:
                connection.request("GET", "/game/state", headers={"X-Api-Key": next(iter(self.keys.values()))})
                response = connection.getresponse()
                if response.status in (401, 403, 429):
                    raise AssertionError(f"kit rejected readiness authentication with HTTP {response.status}")
                return response.status == 200
            except OSError:
                return False
            finally:
                connection.close()
        wait_until(ready, 120, "kit health")
        self.api = Conn(HOST, self.port)

    def call(self, method, path, body=None, headers=None):
        status, response, *_ = self.api.call(method, path, self.admin if headers is None else headers, body)
        if status != 200:
            raise AssertionError(f"kit {method} {path} returned {status}")
        return response

    def state(self):
        return self.call("GET", "/game/state", headers={"X-Api-Key": next(iter(self.keys.values()))})

    def upload(self):
        archive = BytesIO()
        to_zip(generate(1906, teams=len(self.keys)), archive)
        boundary = "spice-live-e2e"
        body = (f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="map.zip"\r\n'
                'Content-Type: application/zip\r\n\r\n').encode() + archive.getvalue() + f"\r\n--{boundary}--\r\n".encode()
        headers = self.admin | {"Content-Type": f"multipart/form-data; boundary={boundary}"}
        request = Request(f"http://{HOST}:{self.port}/admin/map/upload", body, headers, method="POST")
        with urlopen(request, timeout=10) as response:
            return json.load(response)["mapId"]

    def game(self, map_id, tick_ms, ticks, lot_secs, *, public=False, parallel=False):
        teams = self.call("GET", "/admin/teams")
        roster = [row["id"] for row in teams if row["name"] in self.keys]
        assert len(roster) == len(self.keys)
        params = dict(name="Live bot exercise", tickIntervalMs=tick_ms, playingTicks=ticks,
                      auctionRoundDurationSeconds=lot_secs, startingBalance=100000,
                      participatingTeamIds=roster, mapId=map_id, publicStoreVisibility=public,
                      playerStoreRevenueSummaryVisibility=public, playerSupplierAssociationsVisibility=public,
                      exposeQueuedDemand=public, auctionStrategy="ZONE_PARALLEL" if parallel else "SEQUENTIAL")
        game_id = self.call("POST", "/admin/game/init", params)["gameId"]
        self.call("POST", f"/admin/game/{game_id}/publish")
        return game_id

    def begin(self, game_id):
        self.call("POST", f"/admin/game/{game_id}/start-auction")

    def results(self, game_id):
        result = self.call("GET", f"/admin/game/{game_id}/results")
        team = next(iter(self.keys))
        return next(row for row in result["standings"] if row["teamName"] == team)


class Rivals:
    def __init__(self, kit):
        self.kit = kit
        self.stop = threading.Event()
        self.threads = []

    def __enter__(self):
        for index, (name, key) in enumerate(list(self.kit.keys.items())[1:], 1):
            thread = threading.Thread(target=self.play, args=(index, name, key), daemon=True)
            self.threads.append(thread)
            thread.start()
        return self

    def __exit__(self, *_):
        self.stop.set()
        for thread in self.threads:
            thread.join(timeout=.5)

    def play(self, index, name, key):
        headers = {"X-Api-Key": key}
        calls = Conn(HOST, self.kit.port)
        while not self.stop.is_set():
            stream = HTTPConnection(HOST, self.kit.port, timeout=20)
            try:
                calls.call("GET", "/teams/me", headers)
                stream.request("GET", "/stream", headers=headers)
                response = stream.getresponse()
                if response.status != 200:
                    self.stop.wait(2)
                    continue
                attempted, stocked = set(), {}
                supplier = None
                tick, phase, event = 0, "LOBBY", ""
                while not self.stop.is_set() and (line := response.readline()):
                    if line.startswith(b"event:"):
                        event = line[6:].decode().strip()
                        continue
                    if not line.startswith(b"data:"):
                        continue
                    data = json.loads(line[5:])
                    if event == "tick":
                        tick, phase = data["tick"], data["phase"]
                        if phase == "FINISHED":
                            stocked.clear()
                            supplier = None
                    elif event == "auction" and data["status"] == "OPEN":
                        rid = data["roundId"]
                        if rid % 3 == index % 3 and rid not in attempted:
                            attempted.add(rid)
                            if data["currentLeader"] != name:
                                calls.call("POST", "/auction/bid", headers, {"roundId": rid, "amount": 1100 * index})
                    elif event == "market" and phase == "PLAYING" and data["stores"]:
                        if supplier is None:
                            _, rows, *_ = calls.call("GET", "/suppliers", headers)
                            supplier = min(rows, key=lambda row: row["pricePerUnit"])
                        for store in data["stores"]:
                            sid = store["storeId"]
                            if sid not in stocked:
                                calls.call("PUT", f"/stores/{sid}/pricing", headers,
                                           dict(productCategory="PRODUCE", qualityTier="STANDARD", price=34))
                            if tick >= stocked.get(sid, 0):
                                calls.call("POST", "/contracts", headers,
                                           dict(storeId=sid, supplierId=supplier["id"], quantityPerTick=20,
                                                offeredPrice=supplier["pricePerUnit"], durationTicks=3))
                                stocked[sid] = tick + 3
            except (OSError, ValueError, TypeError):
                self.stop.wait(1)
            finally:
                stream.close()


def checkpoint(folder):
    try:
        return json.loads((folder / "live-state.json").read_text())
    except FileNotFoundError:
        return {}


def trace_records(folder):
    return [json.loads(line) for path in sorted(folder.glob("live-*.jsonl"))
            for line in path.read_bytes().splitlines(keepends=True) if line.endswith(b"\n")]


@contextmanager
def launcher(kit, folder, count, *, port=None):
    folder.mkdir()
    config = (ROOT / "config/bot.toml").read_text().replace("games = 3", f"games = {count}")
    path = folder / "test.toml"
    path.write_text(config)
    env = os.environ | {"GAME_URL": f"http://{HOST}:{port or kit.port}", "BOT_LOG_DIR": str(folder),
                        "TEAM_API_KEY": next(iter(kit.keys.values())), "SPICE_ADMIN_SECRET": kit.admin["X-Admin-Secret"]}
    launch = [str(ROOT / "run.sh")] if os.name != "nt" else ["cmd", "/c", str(ROOT / "run.bat")]
    with (folder / "console.txt").open("w") as console:
        process = subprocess.Popen([*launch, "--config", str(path)], cwd=ROOT, env=env,
                                   stdout=console, stderr=subprocess.STDOUT, start_new_session=True)
        try:
            yield process, env, path
        finally:
            stop(process, group=True)


def ready(kit, folder):
    name = next(iter(kit.keys))
    def check():
        state = checkpoint(folder).get("state", {})
        lobby = kit.state().get("lobbyTeams") or []
        return (state.get("phase") == "LOBBY" and
                any(t["name"] == name and t["connected"] for t in lobby))
    wait_until(check, 15, "bot lobby checkpoint and connected stream")


def verify_result(kit, game_id, folder, scenario):
    result = kit.results(game_id)
    if result["ownedStores"] < 1 or result["finalScore"] <= 0 or result["totalRevenue"] <= 0:
        raise AssertionError(f"{scenario} produced an implausible result {result}")
    print(json.dumps({"scenario": scenario, "result": result,
                      "memory": json.loads((folder / "round-memory.json").read_text())}), flush=True)


def finished(folder, number, timeout=100):
    wait_until(lambda: checkpoint(folder).get("games", 0) >= number, timeout, "completed games")


def clean(kit, root, map_id):
    folder = root / "clean"
    gid = kit.game(map_id, 550, 32, 1)
    with launcher(kit, folder, 3) as (bot, env, path):
        ready(kit, folder)
        checked = subprocess.run([sys.executable, "-m", "bot.main", "--check", "--config", str(path)],
                                 env=env, cwd=ROOT, capture_output=True, timeout=10)
        assert checked.returncode == 0, checked.returncode
        duplicate = subprocess.run([sys.executable, "-m", "bot.main", "--config", str(path)],
                                   env=env, cwd=ROOT, capture_output=True, timeout=10)
        assert duplicate.returncode == 4, duplicate.returncode
        for number, (tick_ms, ticks, seconds) in enumerate(((550, 32, 1), (875, 36, 2), (650, 34, 1)), 1):
            if number != 1:
                gid = kit.game(map_id, tick_ms, ticks, seconds, public=number == 2, parallel=number == 3)
                ready(kit, folder)
            kit.begin(gid)
            finished(folder, number)
            verify_result(kit, gid, folder, f"clean-{number}")
            memory = json.loads((folder / "round-memory.json").read_text())
            assert abs(memory["tickIntervalMs"] - tick_ms) < tick_ms * .25
            assert memory["auctionRoundMs"] == seconds * 1000
            assert memory["roundLengthTicks"] == ticks
        assert bot.wait(timeout=10) == 0
    playing_pids = {path.name.rsplit("-", 2)[1] for path in folder.glob("live-*.jsonl")
                    if '"kind":"finished"' in path.read_text()}
    assert len(playing_pids) == 1
    played = [row for row in trace_records(folder) if row["kind"] == "finished"]
    assert len(played) == 3 and all(row["lobbySeen"] for row in played)


def faults(kit, root, map_id):
    folder = root / "faults"
    proxy = subprocess.Popen([sys.executable, str(ROOT / "tools/netem_proxy.py"), f"http://{HOST}:{kit.port}"],
                             stdout=subprocess.PIPE, text=True)
    try:
        port = int(proxy.stdout.readline())
        gid = kit.game(map_id, 1000, 60, 3)
        with launcher(kit, folder, 1, port=port) as (bot, _, _):
            ready(kit, folder)
            kit.begin(gid)
            finished(folder, 1, timeout=150)
            verify_result(kit, gid, folder, "faults")
            assert bot.wait(timeout=10) == 0
    finally:
        stop(proxy)
    records = trace_records(folder)
    errors = [row for row in records if row["kind"] == "response" and row["status"] is None]
    assert errors, "proxy must inject transport failures"
    print(json.dumps({"scenario": "fault-count", "transportFailures": len(errors)}), flush=True)


def stream_outage(kit, root, map_id):
    folder = root / "stream-outage"
    refusal = threading.Event()
    stream_lock = threading.Lock()
    streams = set()

    class RefusingStream(Handler):
        def do_GET(self):
            if self.path != "/stream":
                return super().do_GET()
            with stream_lock:
                refused = refusal.is_set()
                if not refused:
                    streams.add(self.connection)
            if refused:
                self.send_error(500)
                return
            try:
                return super().do_GET()
            except IncompleteRead:
                self.close_connection = True
            finally:
                with stream_lock:
                    streams.discard(self.connection)

    def disconnect():
        with stream_lock:
            refusal.set()
            for conn in streams:
                try:
                    conn.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass

    with Proxy((HOST, 0), urlsplit(f"http://{HOST}:{kit.port}"), (0, 0), 0, 0, 0) as proxy:
        proxy.RequestHandlerClass = RefusingStream
        worker = threading.Thread(target=proxy.serve_forever)
        worker.start()
        try:
            gid = kit.game(map_id, 750, 30, 2)
            with launcher(kit, folder, 1, port=proxy.server_port) as (bot, _, _):
                ready(kit, folder)
                kit.begin(gid)
                name = next(iter(kit.keys))
                wait_until(lambda: sum(row["owner"] == name for row in kit.state()["stores"]) == 2,
                           40, "two auction awards before stream outage")
                disconnect()
                wait_until(lambda: checkpoint(folder).get("state", {}).get("tick", -1) >= 8,
                           50, "trading during stream outage")
                records = trace_records(folder)
                start = next(i for i, row in enumerate(records) if row["kind"] == "rest_fallback")
                assert any(row["kind"] == "response" and row["path"] == "/stream" and row["status"] == 500
                           for row in records)
                writes = [row for row in records[start:] if row["kind"] == "response"
                          and row["method"] != "GET" and row["status"] == 200]
                assert any(row["path"] == "/contracts" for row in writes), "no successful REST-only orders"
                refusal.clear()
                wait_until(lambda: any(row["kind"] == "stream_recovered" for row in trace_records(folder)),
                           15, "stream recovery")
                finished(folder, 1)
                verify_result(kit, gid, folder, "stream-outage")
                assert bot.wait(timeout=10) == 0
                print(json.dumps({"scenario": "stream-recovery", "acceptedRestOnlyWrites": len(writes)}), flush=True)
        finally:
            disconnect()
            proxy.shutdown()
            worker.join()


def child_pid(folder, killed):
    paths = sorted(folder.glob("live-*.jsonl"), reverse=True)
    return next((pid for path in paths if (pid := int(path.name.rsplit("-", 2)[1])) not in killed), None)


def restarts(kit, root, map_id):
    folder = root / "restarts"
    gid = kit.game(map_id, 1000, 50, 3)
    with launcher(kit, folder, 1) as (bot, _, _):
        ready(kit, folder)
        kit.begin(gid)
        killed = set()
        wait_until(lambda: any(info["status"] == 200 for info in
                               checkpoint(folder).get("state", {}).get("bids", {}).values()), 35, "accepted bid")
        pid = child_pid(folder, killed)
        os.kill(pid, signal.SIGKILL)
        killed.add(pid)
        wait_until(lambda: child_pid(folder, killed), 10, "bot restart in auction")
        def active_contracts():
            tick = checkpoint(folder).get("state", {}).get("tick", -1)
            if tick < 5:
                return False
            frame = next((row["body"] for row in reversed(trace_records(folder))
                          if row.get("callback") == "on_tick"), None)
            return frame and any(row["status"] == "ACTIVE" and row["endTick"] >= tick + 3
                                 for row in frame["contracts"]["contracts"])

        wait_until(active_contracts, 85, "live contracts that span the restart")
        pid = child_pid(folder, killed)
        os.kill(pid, signal.SIGKILL)
        killed.add(pid)
        wait_until(lambda: child_pid(folder, killed), 10, "bot restart during trading")
        finished(folder, 1)
        verify_result(kit, gid, folder, "bot-restarts")
        assert bot.wait(timeout=10) == 0
    records = trace_records(folder)
    resumed = [row["phase"] for row in records if row["kind"] == "restored"]
    assert resumed == ["AUCTION", "PLAYING"], resumed
    bids = [row["body"] for row in records if row["kind"] == "request" and row["path"] == "/auction/bid"]
    assert len({(bid["roundId"], bid["amount"]) for bid in bids}) == len(bids), "repeated bid"
    playing = [i for i, row in enumerate(records)
               if row["kind"] == "restored" and row["phase"] == "PLAYING"][0]
    prior_frame = next(row["body"] for row in reversed(records[:playing])
                       if row.get("callback") == "on_tick")
    new_frame = next(row["body"] for row in records[playing:]
                     if row.get("callback") == "on_tick")
    previously_active = {line["contractId"] for line in prior_frame["contracts"]["contracts"]
                         if line["status"] == "ACTIVE" and line["endTick"] > new_frame["tick"]}
    still_active = {line["contractId"] for line in new_frame["contracts"]["contracts"]
                    if line["status"] == "ACTIVE"}
    assert previously_active and previously_active <= still_active, (previously_active, still_active)
    print(json.dumps({"scenario": "restored", "phases": resumed,
                      "survivingContractIds": sorted(previously_active)}), flush=True)


def server_restart(kit, root, map_id):
    folder = root / "server-restart"
    gid = kit.game(map_id, 750, 48, 1)
    with launcher(kit, folder, 1) as (bot, _, _):
        ready(kit, folder)
        kit.begin(gid)
        wait_until(lambda: checkpoint(folder).get("state", {}).get("tick", -1) >= 4, 45, "pre-restart tick")
        live_pid = child_pid(folder, set())
        stop(kit.process)
        kit.start()
        state = kit.state()
        print(json.dumps({"scenario": "server-restart", "returnedPhase": state["phase"],
                          "returnedTick": state["tick"], "botPid": live_pid}), flush=True)
        if state["phase"] == "LOBBY":
            # The bundled server forgets the in-memory scope. Cancel the orphaned
            # game through its admin API and publish its replacement.
            kit.call("POST", f"/admin/game/{gid}/cancel")
            gid = kit.game(map_id, 750, 36, 1)
            ready(kit, folder)
            kit.begin(gid)
        finished(folder, 1)
        verify_result(kit, gid, folder, "server-reconnected")
        assert bot.wait(timeout=10) == 0
        assert child_pid(folder, set()) == live_pid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--java", default="java")
    parser.add_argument("--jar", type=Path, default=Path(KIT) / "game-server/target/retail-sim-0.0.1-SNAPSHOT.jar")
    parser.add_argument("--directory", type=Path)
    scenarios = {"clean": clean, "faults": faults, "restarts": restarts, "server_restart": server_restart,
                 "stream_outage": stream_outage}
    parser.add_argument("scenarios", nargs="*", default=list(scenarios))
    args = parser.parse_args()
    root = args.directory or Path(tempfile.mkdtemp(prefix="spice-live-e2e-"))
    root.mkdir(exist_ok=True)
    kit = Kit(root.resolve(), args.java, args.jar.resolve())
    print(root, flush=True)
    try:
        kit.start()
        map_id = kit.upload()
        with Rivals(kit):
            for name in args.scenarios:
                scenarios[name](kit, root, map_id)
    finally:
        if kit.process is not None:
            stop(kit.process)


if __name__ == "__main__":
    main()
