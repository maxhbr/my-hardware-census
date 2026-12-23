# Hardware Census Web App

A static web app that shows the census entries in a filterable table.

- **Filter by name/vendor/SoC** — free-text search box
- **Filter by kind** — board / shield / sensor / misc buttons
- **Filter by supported features** — feature chips (AND-combined), derived
  from the Zephyr board metadata
- **Image thumbnails** — first column, hotlinked from the published Zephyr
  documentation (never hosted here); entries without a Zephyr board image
  stay blank unless the yaml carries an explicit `image:` URL
- **Filter by interconnects** — dashed chips (AND-combined) for standardized
  mounting connectors (e.g. `arduino-header-r3`, `mikro-bus`); see the
  "Interconnects" section in the top-level README for the vocabulary
- **Details pane** — click a row to expand variants, owned counts,
  supported features, interconnects and documentation links (Zephyr,
  PlatformIO, MicroPython, RIOT, NuttX, Linux, plus any recorded URLs)

## Layout

```
app/
├── build.py    # generates site/census.json from the census YAML + Zephyr
└── site/       # fully static site, no server needed
    ├── index.html
    ├── style.css
    ├── app.js
    └── census.json   (generated)
```

## Build

Run from the repository root:

```sh
python3 app/build.py
```

Requires PyYAML, e.g. via nix:

```sh
nix build nixpkgs#python3Packages.pyyaml --no-link --print-out-paths
PYTHONPATH=<that-path>/lib/python3.14/site-packages python3 app/build.py
```

## Serve

Any static file server works, e.g.:

```sh
nix run nixpkgs#python3 --command python3 -m http.server -d app/site 8000
```

or just open `app/site/index.html` — except that `fetch("census.json")`
is blocked on `file://` URLs in some browsers, so a server is the
reliable option.
