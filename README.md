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
- `interconnects:` — a list of mounting/expansion interconnects; see below
- `image:` — an explicit URL of a picture of the hardware (web-app table
  thumbnail). When omitted and a `zephyr:` link exists, `app/build.py`
  derives it automatically from the image used by the published Zephyr
  documentation (`https://docs.zephyrproject.org/latest/_images/<name>`).
  Images are always hotlinked from their original source — never copied
  into or hosted by this repository.

### Interconnects

The `interconnects:` key (under `census:`) records the physical mounting
interconnects of an entry:

- **Boards** (`type: board`): all connectors the board provides for mounting
  expansions (host side), e.g. `arduino-header-r3`, `st-morpho-header`,
  `mikro-bus`.
- **Shields / sensors / modules**: the interconnect(s) the item is compatible
  with, i.e. what it plugs into, e.g. a Click board lists `mikro-bus`, an
  Arduino shield lists `arduino-header-r3`, a Qwiic/STEMMA QT sensor lists
  `stemma-qt-connector`. Adapter/base boards that additionally expose
  sockets themselves (e.g. a Grove base shield) may list those too — what the
  item plugs into comes first.

Naming follows Zephyr where possible: use the exact devicetree `compatible`
string of the connector binding. The connector bindings live in
`submodules/zephyr/dts/bindings/gpio/` (the nexus bindings that include
`gpio-nexus.yaml`). To find the right name:

```
grep -l "gpio-nexus" submodules/zephyr/dts/bindings/gpio/*.yaml
```

Common values:

- `arduino-header-r3` — Arduino Uno R3 shield headers
- `arduino-mega-header`, `arduino-mkr-header`, `arduino-nano-header` — the
  other Arduino footprints
- `st-morpho-header`, `st-zio-header` — ST Morpho / Zio (Nucleo, Discovery)
- `st,stmod-plus-connector` — ST STMod+ socket
- `mikro-bus` — mikroBUS socket (MikroE Click boards)
- `adafruit-feather-header` — Adafruit Feather footprint
- `digilent,pmod` — Digilent Pmod
- `grove-header` — Seeed Grove connectors
- `stemma-qt-connector` — Adafruit STEMMA QT / SparkFun Qwiic (4-pin JST-SH I2C)
- `ti,boosterpack-header` — TI LaunchPad BoosterPack
- `atmel-xplained-header`, `atmel-xplained-pro-header` — Atmel/Microchip Xplained
- `raspberrypi-40pins-header` — Raspberry Pi 40-pin GPIO header
- `raspberrypi,pico-header` — Raspberry Pi Pico header
- `microbit,edge-connector` — BBC micro:bit edge connector
- `particle-gen3-header` — Particle Gen3 header (Feather-compatible)
- `esp-01-header` — ESP-01 module socket
- `seeed,xiao-gpio` — Seeed XIAO edge header (XIAO and compatible boards)
- `sparkfun,micromod-gpio` — SparkFun MicroMod
- `m5stack,mbus-header`, `m5stack,atom-header`, `m5stack,stamps3-header` — M5Stack

If Zephyr has no binding for a connector, use a short lowercase hyphenated
name without a vendor prefix (names containing a comma are reserved for real
Zephyr compatible strings), e.g. `m5stack-stamp-socket` for the M5Stack Stamp
C3 edge footprint or `d1-mini-header` for the Wemos D1 mini shield ecosystem.
Only add interconnects you are confident about — when unsure, leave the key
out rather than guessing.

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

