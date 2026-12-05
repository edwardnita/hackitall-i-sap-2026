"""Play up to three live Spice Rush games, or validate connectivity."""
import argparse
import asyncio
from pathlib import Path
import sys

from .client import AuthRejected, Client
from .config import environment, load
from .runner import Bot
from .state import AlreadyRunning, InstanceLock, Trace


async def check(client, trace):
    while True:
        me = await client.request("GET", "/teams/me", retry=True)
        state = await client.request("GET", "/game/state", retry=True)
        if not (pause := client.check_auth()):
            break
        await asyncio.sleep(pause)
    if me.status != 200 or state.status != 200 or not isinstance(me.body, dict) or not isinstance(state.body, dict):
        trace.error("connectivity check", f"HTTP {me.status} /teams/me; HTTP {state.status} /game/state")
        print(trace.last_error, file=sys.stderr)
        return 2
    print(trace.redact(f"Connected as {me.body['displayName']} in {state.body['phase']}"))
    return 0


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, OSError, ValueError):
            pass
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("config/bot.toml"))
    parser.add_argument("--check", action="store_true", help="validate configuration and make two read requests")
    args = parser.parse_args()
    try:
        config, scope = load(args.config)
    except (OSError, ValueError, KeyError, AttributeError, TypeError, ImportError) as exc:
        # A TOML error or an invalid URL may include part of the parsed input.
        message = str(exc)
        try:
            env = environment()
            for name in ("TEAM_API_KEY", "TEAM_TOKEN", "ADMIN_SECRET", "SPICE_ADMIN_SECRET"):
                if env.get(name):
                    message = message.replace(env[name], "<redacted>")
        except OSError:
            pass
        print(f"Configuration error ({type(exc).__name__}) {message}", file=sys.stderr)
        return 2
    trace = Trace(config.log_dir, config.rotate_bytes, config.secrets)
    client = Client(config, trace)
    try:
        if args.check:
            return asyncio.run(check(client, trace))
        with InstanceLock(scope):
            asyncio.run(Bot(config, client, trace).run())
        return 0
    except AlreadyRunning:
        print("Another live bot already holds the lock for this team key.", file=sys.stderr)
        return 4
    except AuthRejected as exc:
        print(f"AUTH STOP {exc}. Check the team's credentials.", file=sys.stderr, flush=True)
        return 3
    except KeyboardInterrupt:
        return 130
    except Exception as exc:
        trace.error("fatal", f"{type(exc).__name__} {exc}")
        print(trace.last_error, file=sys.stderr, flush=True)
        return 1
    finally:
        client.close()
        trace.close()


if __name__ == "__main__":
    sys.exit(main())
