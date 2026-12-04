"""Read the three ordinary block-list YAML files distributed with the kit."""
from pathlib import Path
import os
import json

KIT = Path(os.environ.get("SPICERUSH_KIT", Path(__file__).resolve().parents[2] / "SpiceRush"))


def load_map(directory=None):
    if directory is None and (os.environ.get("SPICE_NO_KIT") == "1" or not KIT.is_dir()):
        return json.loads((Path(__file__).with_name("kit") / "map.json").read_text(encoding="utf-8"))
    directory = Path(directory or KIT / "game-server/src/main/resources/config")
    result = {"name": "Default"}
    for group in ("stores", "zones", "suppliers"):
        rows = result[group] = []
        for raw in (directory / (group + ".yaml")).read_text(encoding="utf-8").splitlines():
            line = raw.partition("#")[0].rstrip()
            if not line or line == group + ":":
                continue
            if line.startswith("      - "):
                rows[-1]["stores"].append(line[8:].strip())
                continue
            if line.startswith("  - "):
                rows.append({})
            key, value = line.strip().removeprefix("- ").split(":", 1)
            value = value.strip()
            rows[-1][key] = int(value) if value.isdecimal() else value or []
    return result
