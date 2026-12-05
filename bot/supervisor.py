"""Restart a failed live bot without restarting after completion or a deliberate stop."""
import signal
import subprocess
import sys
import time

from .state import Console


def main():
    command = [sys.executable, "-m", "bot.main", *sys.argv[1:]]
    if "--check" in sys.argv[1:]:
        return subprocess.call(command)
    child = None
    console = Console(sys.stderr)

    def stop(signum, _frame):
        if child is not None and child.poll() is None:
            child.terminate()
            try:
                child.wait(timeout=3)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()
        raise SystemExit(128 + signum)

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    delay = .5
    while True:
        started = time.monotonic()
        child = subprocess.Popen(command)
        status = child.wait()
        if status in (0, 2, 3, 4, 130):
            return status
        if time.monotonic() - started > 30:
            delay = .5
        console.show(f"Live bot exited with status {status}. Restarting in {delay:g}s.")
        time.sleep(delay)
        delay = min(3, delay * 2)


if __name__ == "__main__":
    sys.exit(main())
