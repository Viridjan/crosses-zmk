# Hardware

## Keyboard

- **crosses**, 36-key split, two nice!nano v2 controllers. Shield definition is not in this repo: it comes from `gggw-zmk-keebs` (branch `zephyr-4.1`, folder `boards/shields/crosses/`), pulled by `config/west.yml`.
- The shield also defines 54- and 42-key layouts; this config uses `gggw_crosses_36_layout`.
- Matrix: `col2row` diodes. 36-key rows P0.02 P0.29 P0.31 P0.11, columns P1.15 P1.13 P0.09 P0.10 P1.11 (mirrored on the right). Pin numbers translated from the shield's `pro_micro` numbers via the standard nice!nano map, not verified.
- Release debounce 30 ms (`config/crosses.conf`) against chatter; 15 ms still chattered.

## Halves

| Half | Role | nice!nano USB serial | USB name |
|---|---|---|---|
| right | central (talks to the computer), ZMK Studio over USB | `A1267D593DDFEC3F` | "Crosses BT" |
| left | peripheral | `09EA5BDA174140C8` | ZMK device, no keyboard interface |

The keymap runs on the right half: keymap-only changes need only the right half flashed, but both are normally flashed together.

## Trackballs

- One PMW3610 per half, driver `pmw3610-alt` from gggw. SPI: SCK P0.17, SDIO P0.06, CS P1.00, IRQ P0.20.
- Left trackball: always scrolls (`config/crosses_left.overlay`).
- Right trackball: pointer at 1.5x speed; scrolls while LOWER or LOW_G is held (`config/crosses_right.overlay`). Scroll is inverted on both.

## Display

SSD1306 128x32 OLED on each half (I2C P1.04 / P1.06), `CONFIG_ZMK_DISPLAY=y`.

## Blue LED

The nice!nano blue LED (P0.15) is not driven by this firmware and the shield does not use P0.15. It lights only in the bootloader: fast flicker while a `.uf2` is copied, steady pulse while waiting for firmware, and a short blink at every boot. Blinking while the keyboard works means the half is restarting (power, battery, crash).

## Second keyboard: fakecrosses

`Viridjan/fakecrosses-zmk` (fork of `HeeTuic/zmk-for-crosses`, ZMK v0.3) is a second, similar keyboard. Same 36-key matrix pins and key order, so the keymap fits both, but one firmware cannot drive both:

| | crosses | fakecrosses |
|---|---|---|
| Diodes | `col2row` | `row2col` |
| Trackballs | both halves | right only |
| Trackball SDIO / IRQ | P0.06 / P0.20 | P0.20 / P0.06 |
| Trackball driver | `pmw3610-alt` (gggw) | `pixart,pmw3610` (DoctorWangWang) |
| OLED | yes | not configured |
| ZMK | pinned commit, Zephyr 4.1 | v0.3 |

To build both from this repo: add a `fakecrosses_left/right` shield under `boards/shields/` (copy of the gggw shield with `row2col`, swapped trackball pins, no left trackball), add it to `build.yaml`, and move the trackball listener overrides into per-shield overlays. Not started (2026-12-20).
