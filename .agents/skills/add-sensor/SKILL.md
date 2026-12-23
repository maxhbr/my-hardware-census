---
name: add-sensor
description: Add a sensor that the user owns to the hardware census. Use when the user wants to add, register, catalog, or research a sensor entry (standalone sensor chip, breakout, or module).
---

# Add a sensor

Add one sensor (chip, breakout board, or module) that the user owns to this
hardware census.

## Workflow

### 1. Read the current spec

Read `./README.md` in full before anything else. It is the source of truth
for the directory structure and the expected YAML content, and it evolves —
never rely on remembered layouts. Then look at existing entries under
`./sensors/` and mirror their style. Where existing entries and this skill
disagree, README and existing entries win.

The README is intentionally vague about the layout under `./sensors/.../`.
If no entries exist yet, propose `sensors/${vendor}/${sensor}/${sensor}.yaml`
(with Zephyr-style lowercase underscore naming for the sensor) and confirm
the choice with the user together with your hint questions.

### 2. Ask the user for hints

Ask the user only for what you cannot research yourself, and batch all
questions into one round. Typically useful:

- The exact name or the markings printed on the chip or breakout
- The vendor, if not obvious
- Whether it is a bare chip, a breakout, or a module
- How many units they own (`count`)

If the user's request already contains enough to identify the sensor
unambiguously, skip straight to research.

### 3. Identify the sensor

Sensors have no central registry like boards do. Search in this order:

1. **Zephyr devicetree bindings**:
   `submodules/zephyr/dts/bindings/sensor/` — the binding file (e.g.
   `st,hts221.yaml`) names the vendor and part and describes the interface.
2. **Zephyr drivers**: `submodules/zephyr/drivers/sensor/` — confirms the
   driver and part support.
3. **RIOT drivers**: `submodules/riot/drivers/<sensor>/` — one directory
   per sensor (`include/<sensor>_params.h`, driver docstring). This is the
   closest thing to a sensor registry: it confirms the interface and
   measured quantities.
4. **Linux devicetree bindings**:
   `submodules/linux/Documentation/devicetree/bindings/iio/` (also
   `.../input/`, `.../hwmon/`) — canonical compatible strings for almost
   every sensor part. Heavy fallback only.
5. **PlatformIO docs**: `submodules/platformio-docs/docs/` (rarely has
   sensor entries)
6. **Internet**: vendor datasheet, product page — to confirm and to get the
   full part name and measured quantities.

Record the most useful links as paths relative to the submodule root, e.g.
`zephyr: dts/bindings/sensor/st,hts221.yaml`,
`riot: drivers/hts221/include/hts221_params.h`,
`linux: Documentation/devicetree/bindings/iio/humidity/st,hts221.yaml`.
Omit a link key if that source has no entry.

### 4. Create the entry

```yaml
census:
  type: sensor
  full_name: ST HTS221 humidity and temperature sensor
  zephyr: dts/bindings/sensor/st,hts221.yaml
  interconnects:
    - stemma-qt-connector
  count: 1
```

`count` is how many the user owns. Add further keys (e.g. datasheet links)
only if the README or existing entries establish them.

Zephyr sensor bindings have no pictures, so an explicit `image:` URL (e.g.
the vendor's product photo) is the only way a sensor entry gets a thumbnail
in the web-app; it is always hotlinked, never copied into the repository.

`interconnects:` applies to breakouts and modules: list the interconnects
the item is compatible with, i.e. what it plugs into (see README section
"Interconnects") — a Qwiic/STEMMA QT breakout lists `stemma-qt-connector`,
a Click module lists `mikro-bus`, a Grove module lists `grove-header`, an
XIAO-compatible board lists `seeed,xiao-gpio`. A bare chip has no
interconnects; omit the key. Use the Zephyr connector-binding compatible
names; only record what you are confident about.

### 5. Fallback: INBOX

If you cannot identify the hardware with confidence after research, do not
guess. Write a short note with all hints and findings into `./INBOX/`
(markdown or yaml, named after the hardware), commit that instead, and tell
the user what is missing to promote it to a real entry.

### 6. Commit

Stage only the files you created and commit them in the repo's message
style, e.g. `sensors: add hts221`. Do not sweep unrelated changes into the
commit.
