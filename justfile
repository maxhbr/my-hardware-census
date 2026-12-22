# Hardware census web-app tasks.
# Run from the repository root (or anywhere: just finds this justfile).

# Default: show available recipes.
default:
    @just --list

# PyYAML store path, fetched from nix once per build.
pyyaml := `nix build nixpkgs#python3Packages.pyyaml --no-link --print-out-paths 2>/dev/null` + "/lib/python3.14/site-packages"

# Build app/site/census.json from the census YAML + Zephyr metadata.
build:
    #!/usr/bin/env bash
    set -euo pipefail
    if [ ! -d "{{ pyyaml }}" ]; then
        echo "PyYAML path missing; ensure nix can build python3Packages.pyyaml" >&2
        exit 1
    fi
    PYTHONPATH="{{ pyyaml }}" python3 app/build.py

# Serve the web-app at http://localhost:8000 (build first).
serve port="8000": build
    @echo "Serving on http://localhost:{{ port }}"
    @python3 -m http.server -d app/site {{ port }}
