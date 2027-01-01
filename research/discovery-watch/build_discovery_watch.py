"""Refresh the embedded read-only Discovery Watch catalog from JaviMap defaults."""
import argparse
import json
import re
from pathlib import Path


def render(defaults, source):
    legacy = source.splitlines()[1]
    known = {int(key, 16) for key in re.findall(r"key=0x([0-9a-fA-F]+)", legacy)}
    rows = []
    groups = list(defaults["cards"].items()) + list(defaults["collectibles"].items())
    groups += [("style-magazine", defaults["styles"])]
    for slug, entries in groups:
        for marker, key in entries.items():
            value = int(key, 16)
            if value not in known:
                rows.append(("collectable", key, slug, marker))
                known.add(value)
    for marker, key in defaults["variants"].items():
        rows.append(("stat", key, "unique-weapon", marker))
    for marker, key in defaults["weapon_discovery"].items():
        rows.append(("discovery", key, "weapon-discovery", marker))
    lines = ["-- BEGIN GENERATED CATALOG", "local extra_records={"]
    for kind, key, site, marker in rows:
        if not re.fullmatch(r"0x[0-9a-f]{8}", key):
            raise ValueError("Invalid 32-bit key")
        lines.append("  {kind=%s,key=%s,site=%s,spot=%s}," %
                     (json.dumps(kind), key, json.dumps(site), json.dumps(marker)))
    lines += ["}", "-- END GENERATED CATALOG"]
    return source[:source.index("-- BEGIN GENERATED CATALOG")] + "\n".join(lines) + source[source.index("-- END GENERATED CATALOG") + len("-- END GENERATED CATALOG"):]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--defaults", type=Path, required=True)
    args = parser.parse_args()
    target = Path(__file__).with_name("discovery-watch.luau")
    target.write_text(render(json.loads(args.defaults.read_text(encoding="utf8")), target.read_text(encoding="utf8")), encoding="utf8")
