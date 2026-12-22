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
3. **Internet**: vendor product page, Wikipedia, community docs — as a
   fallback or to confirm.

Record the canonical links as paths relative to the respective submodule
root, e.g.:

- `zephyr: boards/st/disco_l475_iot1/disco_l475_iot1.yaml`
- `platformio-docs: docs/hardware/boards/ststm32/disco-l475vg-iot01a.md`

Omit a link key if that source has no entry.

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
  count: 1
```

`count` is how many the user owns. Add further keys only if the README or
existing entries establish them.

### 5. Fallback: INBOX

If you cannot identify the hardware with confidence after research, do not
guess. Write a short note with all hints and findings into `./INBOX/`
(markdown or yaml, named after the hardware), commit that instead, and tell
the user what is missing to promote it to a real entry.

### 6. Commit

Stage only the files you created and commit them in the repo's message
style, e.g. `boards: add disco_l475_iot1`. Do not sweep unrelated changes
into the commit.
