# Wiki

Notes on the crosses keyboard and this ZMK config. Repo file map: [INDEX.md](../INDEX.md).

| Page | Contents |
|---|---|
| [keymap](keymap.md) | Layers, how to reach them, diagrams, behaviors, shifted symbols |
| [hardware](hardware.md) | Shield, pins, halves and serials, trackballs, display, blue LED |
| [fakecrosses](fakecrosses.md) | Second keyboard: differences, why one firmware can't drive both, plan to build both from this repo |
| [build-and-flash](build-and-flash.md) | CI build, flashing each half, rollback branches, troubleshooting |
| [log](log.md) | Dated changes |

## Upkeep

- When the keymap changes: run `scripts/draw-wiki.py` (redraws `wiki/img/`), update [keymap](keymap.md) (table, shifted symbols) and `crosses.svg`.
- When hardware, pins, flashing or rollback branches change: update the matching page.
- Every change: one line at the top of [log](log.md), "user" on decisions the user made.
- New page: add it to the table above.
