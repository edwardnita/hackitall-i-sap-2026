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
    stopping = []
    console = Console(sys.stderr)

    def stop(signum, _frame):
        # Only flag and signal here. Waiting inside a signal handler deadlocks when the
        # signal lands while the main thread holds Popen's wait lock.
        if not stopping:
            stopping.append((signum, time.monotonic()))
        try:
            if child is not None and child.returncode is None:
                child.terminate()
        except OSError:
            pass

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    delay = .5
    while True:
        if stopping:
            return 128 + stopping[0][0]
        started = time.monotonic()
        child = subprocess.Popen(command)
        while True:
            try:
                status = child.wait(timeout=.25)
                break
            except subprocess.TimeoutExpired:
                if stopping and time.monotonic() - stopping[0][1] > 3:
                    child.kill()
        if stopping:
            return 128 + stopping[0][0]
        if status in (0, 2, 3, 4, 130):
            return status
        if time.monotonic() - started > 30:
            delay = .5
        console.show(f"Live bot exited with status {status}. Restarting in {delay:g}s.")
        time.sleep(delay)
        delay = min(3, delay * 2)


if __name__ == "__main__":
    sys.exit(main())
