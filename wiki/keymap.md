# Keymap

Source: `config/crosses.keymap`, `config/definitions.dtsi`, `config/behaviors.dtsi`. Image: `crosses.svg`.

## Layers

| # | Name | Reached by | Notes |
|---|---|---|---|
| 0 | BASE | default | QWERTY, home-row mods, combos |
| 1 | LOWER | hold left middle thumb, or right outer thumb | F-keys left, numpad right; right trackball scrolls |
| 2 | RAISE | hold right middle thumb (tap = Space) | brackets left, arrows + media right |
| 3 | BASE_G | double-tap right outer thumb | game layer: no home-row mods, no combos |
| 4 | LOW_G | hold left middle thumb in BASE_G | LOWER without home-row mods; right trackball scrolls |
| 5 | RAISE_G | hold right middle thumb in BASE_G | RAISE without home-row mods |
| 6 | ADJUST | hold both middle thumbs (LOWER+RAISE or LOW_G+RAISE_G) | Bluetooth, output, bootloader, reset, Studio unlock |

Layer numbers must match the order of layer nodes in the keymap; `crosses_right.overlay` refers to layers `1 4` by number.

## Diagrams

Each picture puts three layers on one keyboard: the middle of a key is the first layer, top left (green) the second, top right (yellow) the third. Small text under a symbol is what holding the key does (⌘ Gui, ⌥ Alt, ⌃ Ctrl, ⇧ Shift, or a layer). Icons above the keys are combos of the keys they point to. Drawn by `scripts/draw-wiki.py`.

### BASE, LOWER (green), RAISE (yellow)

![BASE, LOWER and RAISE](img/main.svg)

### Game: BASE_G, LOW_G (green), RAISE_G (yellow)

![BASE_G, LOW_G and RAISE_G](img/game.svg)

### ADJUST (both middle thumbs held)

![ADJUST](img/adjust.svg)

## Behaviors

- **Home-row mods** (`MAKE_HRM`): balanced hold-tap, tapping term 280 ms, quick-tap 175 ms, require-prior-idle 150 ms, hold only triggers with a key on the other hand or a thumb.
- **Combos** (BASE only): Q+W Esc, W+E Backspace, E+R Delete; U+I left click, I+O right click, O+P middle click. Timeout 38 ms, idle 150 ms.
- **Mod-morphs**: `,` with Shift sends `;`, `.` with Shift sends `:`.
- **Tap-dance** `td_game` (right outer thumb): hold = LOWER, double-tap = switch to BASE_G (200 ms).
- **Sticky Shift** on the left inner thumb (`LH0`) in BASE.

## Shifted symbols

`! @ # $ % ^ & * ( )` are Shift + `1`…`0` on LOWER, `_` is Shift + `-`, `+` is Shift + `=` (Shift: the home-row Shift on `F`/`J`, or sticky Shift). `!` and `?` also have their own key on RAISE. The separate `@ # $ ^ & % * +` keys were removed on 2026-12-20 (user) because Shift + number already gives them.
