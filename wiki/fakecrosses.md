# Merging with fakecrosses

Can this repo also build the firmware for the second keyboard, **fakecrosses**? Findings from 2026-12-20, from the two repos' shield files. Status: **not started**.

**Short answer:** the keymap fits both, but one `.uf2` cannot drive both. One repo can build both, with a second shield.

## The two repos

| | crosses (this repo) | fakecrosses |
|---|---|---|
| Repo | `Viridjan/crosses-zmk` | `Viridjan/fakecrosses-zmk`, public, fork of `HeeTuic/zmk-for-crosses`, last commit `0b4e61f` (2026-02-13) |
| ZMK | pinned commit (`ac7f75b`), Zephyr 4.1 | `v0.3` |
| CI | `build-user-config.yml@v0.3.0`, manual only | `build-user-config.yml@main`, on push + manual; also `draw.yml` (keymap-drawer to GitHub Pages) |
| Dependencies | `gggw-zmk-keebs` (`zephyr-4.1`), `zmk-helpers` v0.3 | `zmk-helpers` v0.3, `DoctorWangWang/zmk-pmw3610-driver` (`main`) |
| Shield source | `gggw-zmk-keebs` `boards/shields/crosses/` (not in this repo) | in its own repo: `config/boards/shields/crosses/` |
| Board | `nice_nano` | `nice_nano_v2` |
| Keymap | `config/crosses.keymap` + `definitions.dtsi`, `behaviors.dtsi` | `config/crosses.keymap` includes `crosses/base.dtsi` (+ `setup.dtsi`, `bindings.dtsi`), 36-key labels from zmk-helpers |
| Keyboard name | "Crosses BT" | "Crosses" |
| Central | right (`ZMK_SPLIT_ROLE_CENTRAL`) | right (`ZMK_SPLIT_BLE_ROLE_CENTRAL`, the older name) |

## Same on both

- nice!nano, right half central.
- 36-key matrix on the same pins. Rows P0.02 P0.29 P0.31 P0.11; columns (left half, outer to inner) P1.15 P1.13 P0.09 P0.10 P1.11, mirrored on the right. Thumbs on the last row, the 3 inner columns.
- Same key order, so `config/crosses.keymap` works on both without changes.

## Different

| | crosses | fakecrosses |
|---|---|---|
| Diode direction | `col2row` (rows pulled down) | `row2col` (columns pulled down) |
| Matrix size | 5 rows x 12 columns: 54-, 42- and 36-key layouts (extra top row P0.24, extra outer column P0.08) | 4 rows x 12 columns, 36 keys only |
| Physical layout | `gggw_crosses_36_layout` | none defined |
| Trackballs | one per half | right half only |
| Trackball bus | `spi1`: SCK P0.17, SDIO (MOSI/MISO) P0.06, CS P1.00, IRQ P0.20 | `spi0`: SCK P0.17, SDIO P0.20, CS P1.00, IRQ P0.06 (**SDIO and IRQ swapped**) |
| Trackball driver | `pixart,pmw3610-alt` (from gggw) | `pixart,pmw3610` (DoctorWangWang, written for ZMK v0.3) |
| Trackball settings | CPI 800 left / 700 right, `swap-xy`, right `invert-x`/`invert-y`, `force-awake`, input processors (`zip_*`) for scroll, speed, rate limit | Kconfig: CPI 2400 / divider 4, orientation 270, snipe CPI 200, scroll tick 70, invert X, 125 Hz software polling, smart algorithm, `scroll-layers = <1>` |
| OLED | SSD1306 128x32 on each half, I2C P1.04 / P1.06 | not configured (unknown whether the hardware has one) |
| Other config | sleep after 15 min, battery reporting, BLE TX +8 dBm, 2M PHY, experimental BLE, smooth scrolling, report-rate limit | BLE TX +8 dBm, battery report every 60 s |

The shield metadata in fakecrosses (`crosses.zmk.yml`) points to the gggw crosses PCB and lists underglow; the config enables none.

## Why one firmware cannot drive both

- **Diode direction** is fixed by the PCB. Firmware with the wrong direction reads no keys at all.
- **Trackball pins**: the data and interrupt lines are swapped, so the other board's trackball firmware talks to the wrong pins and the trackball stays dead.

## How one repo could build both

1. Add a shield `fakecrosses_left` / `fakecrosses_right` under this repo's `boards/shields/fakecrosses/` (the repo is a Zephyr module with `board_root: .`, see `zephyr/module.yml`). Start from the gggw crosses shield and change:
   - `diode-direction = "row2col"`, pull-downs on the columns instead of the rows;
   - right half trackball: SDIO P0.20, IRQ P0.06;
   - no left trackball (left half: no SPI, no `trackball_peripheral`);
   - no OLED, unless the hardware has one;
   - keep or redefine `gggw_crosses_36_layout`, because `crosses.keymap` selects it.
2. Trackball driver: port the fakecrosses settings to `pmw3610-alt` (already in the build), or add DoctorWangWang's driver to `config/west.yml`. That driver targets ZMK v0.3 and may not build on Zephyr 4.1: **the riskiest step**.
3. Move the trackball listener overrides out of `config/crosses_left.overlay` / `crosses_right.overlay` into per-shield overlays (`config/fakecrosses_right.overlay`): they reference gggw's `trackball_peripheral*` and `trackball_central_listener` nodes, which the new shield won't have under the same names.
4. Add `fakecrosses_left` and `fakecrosses_right` to `build.yaml` with their own `artifact-name`. CI then builds four firmware files from the same keymap.
5. Flash the fakecrosses halves with their own files; keep a separate `flashed/` rollback branch naming scheme for them.

## Open questions

- Does the fakecrosses hardware have an OLED, or a left trackball?
- Pin numbers on the crosses side were translated from the gggw shield's `pro_micro` numbers using the standard nice!nano map, not checked against the board definition.
- Is fakecrosses the same PCB with diodes soldered the other way, or a different PCB? Its shield metadata points to the gggw crosses PCB.
