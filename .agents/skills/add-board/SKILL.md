---
name: add-board
description: Add a devboard or MCU that the user owns to the hardware census. Use when the user wants to add, register, catalog, or research a devboard, MCU, or evaluation board entry.
---

# Add a board

Add one devboard or MCU that the user owns to this hardware census.

## Workflow

### 1. Read the current spec

Read `./README.md` in full before anything else. It is the source of truth
for the directory structure and the expected YAML content, and it evolves —
never rely on remembered layouts. Then look at existing entries under
`./boards/` and mirror their style. Where existing entries and this skill
disagree, README and existing entries win.

### 2. Ask the user for hints

Ask the user only for what you cannot research yourself, and batch all
questions into one round. Typically useful:

- The exact name or the markings printed on the board
- The vendor, if not obvious
- How many units they own (`count`)
- Any context that disambiguates similar boards (revision, variant)

If the user's request already contains enough to identify the board
unambiguously, skip straight to research.

### 3. Identify the board

Search in this order:

1. **Zephyr**: `submodules/zephyr/boards/` — grep for name fragments in
   `**/board.yml`. The `board.yml` gives `name`, `full_name`, `vendor`,
   `socs`; the per-board `<board>.yaml` gives supported features, ram,
   flash, toolchains.
2. **PlatformIO docs**: `submodules/platformio-docs/docs/hardware/boards/<platform>/<board>.md`
3. **MicroPython**: `submodules/micropython/ports/*/boards/` — grep for
   name fragments in the board directories (`mpconfigboard.h`/`board.json`
   and `pins.csv` hold the metadata). Covers hobby/vendor boards Zephyr
   lacks.
4. **RIOT**: `submodules/riot/boards/` — grep for name fragments in
   `*/periph_conf.h`, `*/doc.md` and `Makefile.dep` (newer RIOT has no
   board.h).
5. **NuttX**: `submodules/nuttx/boards/<arch>/<family>/<board>/` — grep
   in `scripts/*/*defconfig` and `src/` (vendor EVBs especially).
6. **Linux**: `submodules/linux/arch/arm/boot/dts/` (vendor subdirs like
   `st/`) and `arch/arm64/boot/dts/<vendor>/` — the board device tree.
   Heavy fallback only, and note mainline coverage of hobby devboards is
   sparse (mostly SoC EVBs like disco/eval boards; Nucleos are absent).
7. **Internet**: vendor product page, Wikipedia, community docs — as a
   fallback or to confirm.

If the user gives a USB VID:PID (or `lsusb` output), look it up in
`data/usb.ids` first — it often pins down the exact board or its
interface chip.

Record the canonical links as paths relative to the respective submodule
root, e.g.:

- `zephyr: boards/st/disco_l475_iot1/disco_l475_iot1.yaml`
- `platformio-docs: docs/hardware/boards/ststm32/disco-l475vg-iot01a.md`
- `micropython: ports/stm32/boards/NUCLEO_F446RE/mpconfigboard.h`
- `riot: boards/nucleo-f446re/periph_conf.h`
- `nuttx: boards/arm/stm32f4/nucleo-f446re/src/nucleo-f446re.h`
- `linux: arch/arm/boot/dts/st/stm32f429-disco.dts`

Omit a link key if that source has no entry. Do not chase links in every
source — the first source that identifies the board plus one confirmation
is enough.

### 4. Create the entry

Create `boards/${provider}/${board}/${board}.yaml`, using Zephyr naming for
provider and board where possible (see README). Content, per the README
example:

```yaml
census:
  type: board
  full_name: Disco L475 IOT01 (B-L475E-IOT01A)
  zephyr: boards/st/disco_l475_iot1/disco_l475_iot1.yaml
  platformio-docs: docs/hardware/boards/ststm32/disco-l475vg-iot01a.md
  interconnects:
    - arduino-header-r3
    - st-morpho-header
  count: 1
```

`count` is how many the user owns. Add further keys only if the README or
existing entries establish them.

Do NOT add an `image:` key for boards that have a `zephyr:` link: the
web-app build derives the thumbnail automatically from the published Zephyr
documentation (hotlinked, never copied). Only set an explicit `image:` URL
when there is no usable Zephyr image, e.g. for boards Zephyr does not know.

`interconnects:` lists the mounting connectors the board provides (host
side), using the Zephyr connector-binding compatible names from the README
section "Interconnects" (e.g. `arduino-header-r3`, `st-morpho-header`,
`mikro-bus`, `stemma-qt-connector`). For boards with a `zephyr:` link the
devicetree usually names them — grep the board directory in the zephyr
submodule for the connector compatibles (also check `*.dtsi` like
`arduino_r3_connector.dtsi`). Also check the vendor documentation for
connectors Zephyr does not model. Only record what you are confident about;
omit the key if nothing is known.

### 5. Fallback: INBOX

If you cannot identify the hardware with confidence after research, do not
guess. Write a short note with all hints and findings into `./INBOX/`
(markdown or yaml, named after the hardware), commit that instead, and tell
the user what is missing to promote it to a real entry.

### 6. Commit

Stage only the files you created and commit them in the repo's message
style, e.g. `boards: add disco_l475_iot1`. Do not sweep unrelated changes
into the commit.
