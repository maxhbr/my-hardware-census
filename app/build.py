#!/usr/bin/env python3
"""Build the census web-app.

Reads all census YAML entries under boards/, sensors/ and misc/, enriches
them with Zephyr metadata (board.yml + per-variant board yaml: features,
ram, flash, arch, socs), and writes a static JSON bundle plus a small
generated-by stamp into app/site/.

Run from the repository root:

    python3 app/build.py

The site itself (index.html, app.js, style.css) is fully static; this
script only regenerates census.json.
"""

import json
import shutil
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
APP = REPO / "app"
SITE = APP / "site"

ENTRY_DIRS = ("boards", "sensors", "misc")
LINK_LABELS = {
    "zephyr": "Zephyr",
    "platformio-docs": "PlatformIO docs",
    "micropython": "MicroPython",
    "riot": "RIOT OS",
    "nuttx": "NuttX",
    "linux": "Linux",
}
# where each link key lives inside the submodules checkout
LINK_BASES = {
    "zephyr": "zephyr",
    "platformio-docs": "platformio-docs",
    "micropython": "micropython",
    "riot": "riot",
    "nuttx": "nuttx",
    "linux": "linux",
}


def load_yaml(path: Path):
    try:
        with open(path, encoding="utf-8") as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        return None
    except yaml.YAMLError as e:
        print(f"warn: cannot parse {path}: {e}", file=sys.stderr)
        return None


def zephyr_metadata(rel: str):
    """Return Zephyr hw metadata for a board yaml path relative to the zephyr
    submodule root, e.g. boards/seeed/xiao_ble/xiao_ble.yaml"""
    sub = REPO / "submodules" / "zephyr"
    meta = {}
    if rel:
        doc = load_yaml(sub / rel)
        if doc:
            meta["supported"] = doc.get("supported") or []
            meta["ram"] = doc.get("ram")
            meta["flash"] = doc.get("flash")
            meta["arch"] = doc.get("arch")
            # board.yml next to the yaml carries full_name / socs
        rel_posix = Path(rel)
        board_yml = sub / rel_posix.parent / "board.yml"
        by = load_yaml(board_yml)
        if by and by.get("board"):
            b = by["board"]
            meta["full_name"] = b.get("full_name")
            socs = [s.get("name") for s in b.get("socs") or [] if s.get("name")]
            if socs:
                meta["socs"] = socs
    return meta


def main():
    SITE.mkdir(exist_ok=True)

    entries = []
    for top in ENTRY_DIRS:
        base = REPO / top
        if not base.is_dir():
            continue
        for yml in sorted(base.rglob("*.yaml")):
            doc = load_yaml(yml)
            if not isinstance(doc, dict):
                if doc is not None:
                    print(f"warn: {yml} is not a mapping", file=sys.stderr)
                continue
            census = doc.get("census")
            if not isinstance(census, dict):
                print(f"warn: {yml} has no census key", file=sys.stderr)
                continue

            kind = census.get("type") or (top[:-1] if top != "misc" else "misc")
            rel = yml.relative_to(REPO).as_posix()

            # explicit census keys fill gaps where no Zephyr board yaml
            # exists (e.g. boards Zephyr does not support)
            explicit = {
                k: census[k]
                for k in ("soc", "ram", "flash")
                if census.get(k) is not None
            }

            entry = {
                "id": rel,
                "name": census.get("full_name") or yml.stem,
                "kind": kind,
                "vendor": census.get("vendor")
                or (yml.relative_to(base).parts[0] if yml.relative_to(base).parts else None),
                "count": census.get("count"),
                "urls": census.get("urls") or [],
                "interconnects": census.get("interconnects") or [],
                "links": {
                    k: v for k, v in census.items() if k in LINK_LABELS and v
                },
                "notes": census.get("notes"),
                "variants": [],
            }

            variants = census.get("variants") or []
            if variants:
                for var in variants:
                    if not isinstance(var, dict):
                        continue
                    # variants inherit link keys from the entry unless they
                    # override them
                    vlinks = dict(entry["links"])
                    vlinks.update({k: v for k, v in var.items() if k in LINK_LABELS and v})
                    vd = {
                        "name": var.get("name") or entry["name"],
                        "count": var.get("count"),
                        "links": vlinks,
                    }
                    # variant-level explicit keys override the entry's
                    vexplicit = dict(explicit)
                    vexplicit.update({
                        k: var[k]
                        for k in ("soc", "ram", "flash")
                        if var.get(k) is not None
                    })
                    zrel = var.get("zephyr") or census.get("zephyr")
                    if zrel:
                        vd["zephyr"] = zephyr_metadata(zrel)
                    if vexplicit:
                        vd["explicit"] = vexplicit
                    entry["variants"].append(vd)
            else:
                # no explicit variants: treat the entry itself as one variant
                zrel = census.get("zephyr")
                vd = {
                    "name": entry["name"],
                    "count": entry["count"],
                    "links": entry["links"],
                }
                if zrel:
                    vd["zephyr"] = zephyr_metadata(zrel)
                if explicit:
                    vd["explicit"] = explicit
                entry["variants"].append(vd)

            entries.append(entry)

    # collect the union of supported features for the filter
    feats = set()
    for e in entries:
        for v in e["variants"]:
            for f in (v.get("zephyr") or {}).get("supported") or []:
                # normalize "netif:openthread" style entries to base feature
                feats.add(f.split(":")[0])
    features = sorted(feats)

    # collect the union of interconnects for the filter
    iconns = set()
    for e in entries:
        iconns.update(e.get("interconnects") or [])
    interconnects = sorted(iconns)

    bundle = {
        "generated_at": None,  # set below; non-deterministic for reproducibility
        "features": features,
        "interconnects": interconnects,
        "entries": entries,
    }
    # write deterministic JSON (no timestamp: keeps builds reproducible)
    out = SITE / "census.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(bundle, f, indent=1, sort_keys=True)
        f.write("\n")
    print(f"wrote {out} ({len(entries)} entries, {len(features)} features)")


if __name__ == "__main__":
    main()
