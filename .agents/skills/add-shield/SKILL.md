---
name: add-shield
description: Add a shield that the user owns to the hardware census. Use when the user wants to add, register, catalog, or research a shield, featherwing, or expansion board entry.
---

# Add a shield

Add one shield (plug-on expansion board, featherwing, hat, etc.) that the
user owns to this hardware census.

## Workflow

### 1. Read the current spec

Read `./README.md` in full before anything else. It is the source of truth
for the directory structure and the expected YAML content, and it evolves —
never rely on remembered layouts. Then look at existing entries under
`./boards/shields/` and mirror their style. Where existing entries and this
skill disagree, README and existing entries win.

### 2. Ask the user for hints

Ask the user only for what you cannot research yourself, and batch all
questions into one round. Typically useful:

- The exact name or the markings printed on the shield
- The vendor, if not obvious
- Which boards it plugs onto (Arduino Uno, Feather, Nano, ...)
- How many units they own (`count`)

If the user's request already contains enough to identify the shield
unambiguously, skip straight to research.

### 3. Identify the shield

Search in this order:

1. **Zephyr**: `submodules/zephyr/boards/shields/` — note that Zephyr keeps
   shields in one flat directory, with the vendor as a name prefix (e.g.
   `adafruit_2_8_tft_touch_v2/shield.yml`). Grep for name fragments in
   `**/shield.yml`. The `shield.yml` gives `name`, `full_name`, `vendor`,
   and `supported_features` (per variant).
2. **PlatformIO docs**: `submodules/platformio-docs/docs/` (shields may
   appear under hardware or peripheral docs, if at all)
3. **Internet**: vendor product page, community docs — as a fallback or to
   confirm.

Record the Zephyr link as a path relative to the submodule root, e.g.
`zephyr: boards/shields/adafruit_2_8_tft_touch_v2/shield.yml`.

### 4. Create the entry

The census mirrors Zephyr's board layout but groups shields by provider:
`boards/shields/${provider}/${shield}/${shield}.yaml`. Use the Zephyr
naming; when the Zephyr shield name starts with the vendor prefix, strip the
redundant prefix for the directory and file name (e.g. provider
`adafruit`, shield `adafruit_2_8_tft_touch_v2` → entry
`boards/shields/adafruit/2_8_tft_touch_v2/2_8_tft_touch_v2.yaml`), unless
existing entries or the README say otherwise.

```yaml
census:
  type: shield
  full_name: Adafruit 2.8" TFT Touch Shield V2 (Uno)
  zephyr: boards/shields/adafruit_2_8_tft_touch_v2/shield.yml
  interconnects:
    - arduino-header-r3
  count: 1
```

`count` is how many the user owns. Add further keys (e.g.
`platformio-docs:`) only if the README or existing entries establish them.

An `image:` key is only needed when the shield has no `zephyr:` link with a
picture in the published Zephyr documentation (from where the web-app build
derives and hotlinks the thumbnail automatically).

`interconnects:` lists the interconnects the shield is compatible with, i.e.
what it plugs into (see README section "Interconnects"): an Arduino shield
lists `arduino-header-r3`, a Click board lists `mikro-bus`, a FeatherWing
lists `adafruit-feather-header`. Base/adapter boards that additionally
expose sockets themselves (e.g. a Grove base shield listing `grove-header`)
list those after what they plug into. Use the Zephyr connector-binding
compatible names; only record what you are confident about, omit the key if
nothing is known.

### 5. Fallback: INBOX

If you cannot identify the hardware with confidence after research, do not
guess. Write a short note with all hints and findings into `./INBOX/`
(markdown or yaml, named after the hardware), commit that instead, and tell
the user what is missing to promote it to a real entry.

### 6. Commit

Stage only the files you created and commit them in the repo's message
style, e.g. `shields: add 2_8_tft_touch_v2`. Do not sweep unrelated changes
into the commit.
