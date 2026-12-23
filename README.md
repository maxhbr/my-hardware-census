# My Hardware Census

[Web app](https://maxhbr.github.io/my-hardware-census/)

I want to create an index and overview of all hardware that I own, especially

- Devboards and MCUs
- Shields
- Sensors

# Approach:

## 1. Put it in a directory structure:

They should follow the structure in ./submodules/zephyr/boards/ for boards and shields

- Boards: ./boards/${provider}/${board}/
- Shields: ./boards/shields/${provider}/${board}/
- Sensors: ./sensors/.../
- Anything else: ./misc/.../

## 2. A yaml file per entry

The Board "Disco L475 IOT01 (B-L475E-IOT01A)" should get a file `/boards/st/disco_l475_iot1/disco_l475_iot1.yaml`.
This name is following the zephyr naming if possible (see ./submodules/zephyr/boards/st/disco_l475_iot1 ).

The index.yaml for a Board contains:

```
census:
  type: board
  full_name: Disco L475 IOT01 (B-L475E-IOT01A)
  zephyr: boards/st/disco_l475_iot1/disco_l475_iot1.yaml
  platformio-docs: docs/hardware/boards/ststm32/disco-l475vg-iot01a.md
  count: 1
```

It contains information about how many I own and it should link to zephyr if possible.
It might also link other sources like the platformio database.

Allowed link keys and their path bases (path relative to the submodule root):

- `zephyr:` — submodules/zephyr
- `platformio-docs:` — submodules/platformio-docs
- `micropython:` — submodules/micropython
- `riot:` — submodules/riot
- `nuttx:` — submodules/nuttx
- `linux:` — submodules/linux 

Entries may also carry:

- `urls:` — a list of relevant URLs (vendor product page, wiki, documentation) that are not covered by one of the submodule link keys above
- `soc:` — the SoC/MCU name, used by the web-app when the board is not in
  Zephyr (e.g. `esp32c3`); variants may override it
- `ram:` / `flash:` — KB values for the same purpose; variants may override them

### There should be an INBOX

There is one directory ./INBOX/ that contains hints and ideas that are not yet fully understood and added to the database.

## 3. skills in this Repo that instruct an agent to research and add the entries for some hardware

The skills should work for pi-coding-agent and hermes and freehand.

## 4. There should be a simple web-app
It shows the hardware in a filterable table.
It should be enriched with the metadata with conten of zephyr yaml like supported features.
It should link the zephyr documentation and other documentations.

# Data sources

Reference databases live in ./submodules/, ID databases are vendored in ./data/.
All submodules are shallow clones (`shallow = true` in .gitmodules) to keep the
repo lightweight — they carry data, not history.

Submodules:

- `submodules/zephyr` — boards/boards.yml metadata, board yaml (features, ram,
  flash), shields, sensor dts bindings and drivers. Primary source.
- `submodules/platformio-docs` — prose docs per board/platform.
- `submodules/micropython` — ports/*/boards/* : hobby/vendor boards Zephyr
  lacks (Pyboard, many ST/ESP variants, Adafruit boards via ports).
- `submodules/riot` — boards/* plus drivers/* which double as a sensor
  registry (interface, measurements via params).
- `submodules/nuttx` — boards/** : very large board support database, good
  fallback for vendor EVBs.
- `submodules/linux` — kernel device trees (arch/*/boot/dts, vendor
  subdirs) and devicetree bindings (Documentation/devicetree/bindings/),
  the canonical compatible strings for sensors. Heavy; use as fallback,
  not first hit. Mainline coverage of hobby devboards is sparse — its
  strength is the sensor bindings.

Vendored data files:

- `data/usb.ids` — USB VID:PID database (from https://github.com/vcrhonek/hwdata)
- `data/pci.ids` — PCI ID database (same source)

Refresh sources with:

```
git submodule update --remote --depth 1   # update submodules (stays shallow)
curl -fsSL -o data/usb.ids https://raw.githubusercontent.com/vcrhonek/hwdata/master/usb.ids
curl -fsSL -o data/pci.ids https://raw.githubusercontent.com/vcrhonek/hwdata/master/pci.ids
```

