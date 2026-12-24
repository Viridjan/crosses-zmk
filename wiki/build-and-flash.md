# Build and flash

## Build

CI only, manual trigger. No local build setup.

```bash
gh workflow run build.yml --ref <branch>
gh run list --workflow build.yml --limit 1          # get the run id
gh run watch <id> --exit-status
gh run download <id> -D <dir>                        # firmware/crosses_36_{left,right}.uf2, settings_reset
```

A build takes 3 to 6 minutes. `build.yaml` builds `crosses_left`, `crosses_right` (with ZMK Studio) and `settings_reset`.

## Flash

1. Wait until the firmware is downloaded. The bootloader does not wait forever: a half put in bootloader before the file was ready went back to normal after about 15 s.
2. Plug in the **right** half, double-tap reset: USB drive `NICENANO` appears. Copy `crosses_36_right.uf2` onto it. The drive disappears and the half restarts.
3. Same for the **left** half with `crosses_36_left.uf2`.

The drive does not say which half it is: flash one half at a time. The USB serial number does (see [hardware](hardware.md#halves)): `udevadm info` or the kernel log (`journalctl -k`) shows it. A half can also enter the bootloader by itself (double reset from a bad USB contact or a bumped reset button), so check the serial before copying.

The ADJUST layer also has `Boot` (outer bottom corners) and `Reset` keys.

## Rollback

Before flashing a new layout, push the commit that is on the keyboard to a `flashed/<date>` branch, then rebuild it with `gh workflow run build.yml --ref flashed/<date>`. Existing: `flashed/2026-11-25`, `flashed/2026-12-20`, `flashed/2026-12-20b`, `flashed/2026-12-24`.

## Problems

- Halves do not connect to each other or to the computer: flash `settings_reset` on both halves, then the normal firmware, and pair again.
- Changes made in ZMK Studio are stored on the keyboard and override the keymap file until reset.
