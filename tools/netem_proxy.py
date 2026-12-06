"""Local HTTP fault proxy for live-bot tests. Delays are uniform per HTTP trip."""
import argparse
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import queue
import random
import socket
import threading
import time
from urllib.parse import urlsplit


HOP_HEADERS = {"connection", "transfer-encoding", "keep-alive", "proxy-connection", "upgrade",
               "te", "trailer", "proxy-authorization", "proxy-authenticate", "content-length", "host"}


class Proxy(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address, upstream, delay, drop, timeout, seed):
        super().__init__(address, Handler)
        self.upstream = upstream
        self.delay = delay
        self.drop, self.timeout = drop, timeout
        self.random = random.Random(seed)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *_):
        pass  # Never persist raw test requests.

    def exchange(self):
        delay = self.server.random.uniform(*self.server.delay) / 2000
        fault = self.server.random.random() if self.path != "/stream" else 1
        upstream = HTTPConnection(self.server.upstream.hostname, self.server.upstream.port, timeout=22)
        try:
            body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            if fault < self.server.drop:
                self.connection.shutdown(socket.SHUT_RDWR)
                self.close_connection = True
                return
            time.sleep(delay)
            headers = {k: v for k, v in self.headers.items() if k.lower() not in HOP_HEADERS}
            upstream.request(self.command, self.path, body or None, headers)
            response = upstream.getresponse()
            if fault < self.server.drop + self.server.timeout:
                # The upstream can commit a mutation even though its client times out.
                time.sleep(2)
                self.close_connection = True
                return
            streaming = self.path == "/stream" and response.status == 200
            time.sleep(delay)
            self.send_response_only(response.status)
            for k, v in response.getheaders():
                if k.lower() not in HOP_HEADERS:
                    self.send_header(k, v)
            if streaming:
                self.send_header("Transfer-Encoding", "chunked")
                self.end_headers()
                # A network adds latency, it does not queue: a reader stamps each chunk on arrival and
                # the writer delivers it `delay` later, so the feed lags by a constant instead of drifting.
                chunks = queue.Queue()

                def read():
                    try:
                        while chunk := response.read1(65536):
                            chunks.put((time.monotonic(), chunk))
                    except Exception:  # IncompleteRead, reset or closed by the writer: end the stream
                        pass
                    finally:
                        chunks.put((time.monotonic(), b""))

                threading.Thread(target=read, daemon=True).start()
                while True:
                    arrived, chunk = chunks.get()
                    if not chunk:
                        break
                    time.sleep(max(0., arrived + delay - time.monotonic()))
                    self.wfile.write(f"{len(chunk):x}\r\n".encode() + chunk + b"\r\n")
                    self.wfile.flush()
                self.wfile.write(b"0\r\n\r\n")
            else:
                data = response.read()
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                self.wfile.flush()
                return
        except (OSError, ValueError):
            pass
        finally:
            upstream.close()
        self.close_connection = True

    do_GET = do_POST = do_PUT = do_DELETE = exchange


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("upstream", help="local kit HTTP origin")
    parser.add_argument("--port", type=int, default=0, help="listen on loopback; 0 chooses a free port")
    parser.add_argument("--min-ms", type=float, default=50)
    parser.add_argument("--max-ms", type=float, default=500)
    parser.add_argument("--drop", type=float, default=.03)
    parser.add_argument("--timeout", type=float, default=.03)
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()
    target = urlsplit(args.upstream)
    if target.scheme != "http" or target.hostname not in ("127.0.0.1", "localhost") or target.port is None:
        parser.error("upstream must be an explicit loopback HTTP host and port")
    if not 0 <= args.drop + args.timeout <= 1 or min(args.drop, args.timeout) < 0:
        parser.error("fault probabilities must be nonnegative and total at most 1")
    if not 0 <= args.min_ms <= args.max_ms:
        parser.error("latency range must be nonnegative and ordered")
    with Proxy(("127.0.0.1", args.port), target, (args.min_ms, args.max_ms),
               args.drop, args.timeout, args.seed) as server:
        print(server.server_port, flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
