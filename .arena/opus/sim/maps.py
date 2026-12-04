"""Read the three ordinary block-list YAML files distributed with the kit."""
from pathlib import Path
import os

KIT = Path(os.environ.get("SPICERUSH_KIT", Path(__file__).resolve().parents[2] / "SpiceRush"))
if "SPICERUSH_KIT" not in os.environ and not KIT.exists():
    # A copy nested inside the repo (for example .arena/<name>) finds the kit next to the repo.
    KIT = next((d / "SpiceRush" for d in Path(__file__).resolve().parents if (d / "SpiceRush").is_dir()), KIT)


def load_map(directory=None):
    directory = Path(directory or KIT / "game-server/src/main/resources/config")
    result = {"name": "Default"}
    for group in ("stores", "zones", "suppliers"):
        rows = result[group] = []
        for raw in (directory / (group + ".yaml")).read_text().splitlines():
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
