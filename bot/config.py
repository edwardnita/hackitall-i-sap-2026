"""Strategy settings, reread whenever config/strategy.toml changes."""
import os
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STRATEGY_FILE = ROOT / "config" / "strategy.toml"


def load_env() -> None:
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


class LiveConfig:
    def __init__(self, path: Path = STRATEGY_FILE):
        self.path = path
        self._mtime = 0.0
        self.values: dict = {}
        self.reload()

    def reload(self) -> bool:
        """Reload if the file changed. Keeps the last good values on a bad edit."""
        try:
            mtime = self.path.stat().st_mtime
            if mtime == self._mtime:
                return False
            values = tomllib.loads(self.path.read_text())
        except (OSError, tomllib.TOMLDecodeError) as e:
            print(f"[config] keeping previous settings: {e}")
            return False
        self._mtime, self.values = mtime, values
        return True

    def __getitem__(self, key):
        return self.values[key]
