---
name: add-hardware
description: Add any piece of hardware the user owns to the hardware census. Use when the user wants to add hardware but the type (board, shield, sensor) is unclear, or when adding several items at once. Dispatches to add-board, add-shield, or add-sensor.
---

# Add hardware

Dispatch skill: figure out what kind of hardware the user means, then follow
the matching specific skill.

## Workflow

### 1. Read the current spec

Read `./README.md` in full before anything else. It defines the hardware
categories and the directory layout, and it evolves.

### 2. Determine the type

For each item the user wants to add, decide:

- **Board** — a devboard, MCU, or evaluation board with its own MCU:
  → follow `.agents/skills/add-board/SKILL.md`
- **Shield** — plugs onto another board (shield, featherwing, hat, cape):
  → follow `.agents/skills/add-shield/SKILL.md`
- **Sensor** — a standalone sensor chip, breakout, or module:
  → follow `.agents/skills/add-sensor/SKILL.md`
- **None of these** — power supplies, programmers, cables, tools, cases:
  no specific skill exists. Follow the generic flow from README section
  into `./misc/.../`: ask for hints, research in the submodules and on the
  internet, create the entry with `type: misc`, fall back to `./INBOX/`
  when identification is uncertain, and commit.

Read the chosen skill file in full and follow it. If the type is ambiguous
even after research, ask the user once, together with the hint questions the
skill prescribes.

### 3. Multiple items

Process multiple items one at a time: identify, create the entry, and commit
before moving to the next item. Ask all hint questions for all items in one
round if possible.

### 4. Commit

Each entry is committed on its own (the specific skills describe the commit
style). Stage only the files you created.
