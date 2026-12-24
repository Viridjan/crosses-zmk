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

Legend: top-left = LOWER / LOW_G, top-right = RAISE / RAISE_G, center = base tap. `A/⌃` = tap A, hold Ctrl (⌃ Ctrl, ⌥ Alt, ❖ Gui, ⇧ Shift). `x ⇧y` = Shift gives y. Labels on the top border are combos of the two keys below them. `<L>` LOWER, `<R>` RAISE. Empty = nothing.

### BASE + LOWER + RAISE

```
┌─────────⎋─────────⌫─────────⌦─────────┬─────────┐    ┌─────────┬────────LMB───────RMB───────MMB────────┐
│F1      <│F2      >│F3      {│F4      }│F5       │    │        !│7        │8        │9        │-        │
│    Q    │    W    │    E    │    R    │    T    │    │    Y    │    U    │    I    │    O    │    P    │
├─────────┼─────────┼─────────┼─────────┼─────────┤    ├─────────┼─────────┼─────────┼─────────┼─────────┤
│F6      [│F7      ]│F8      (│F9      )│F10      │    │        ?│4       ←│5       ↓│6       ↑│0       →│
│   A/⌃   │   S/⌥   │   D/❖   │   F/⇧   │    G    │    │    H    │   J/⇧   │   K/❖   │   L/⌥   │  ' ⇧"/⌃ │
├─────────┼─────────┼─────────┼─────────┼─────────┤    ├─────────┼─────────┼─────────┼─────────┼─────────┤
│PrSc PrSc│        \│        /│F11     |│F12      │    │       ▶‖│1      |◀│2      ♪-│3      ♪+│=      ▶|│
│   ` ⇧~  │    Z    │    X    │    C    │    V    │    │    B    │    N    │    M    │   , ⇧;  │   . ⇧:  │
└─────────┴─────────┼─────────┼─────────┼─────────┤    ├─────────┼─────────┼─────────┼─────────┴─────────┘
                    │         │         │         │    │         │         │         │
                    │    ⇥    │   <L>   │ ⇧ sticky│    │    ↵    │  ␣/<R>  │   <L>   │
                    └─────────┴─────────┴─────────┘    └─────────┴─────────┴─────────┘
```

### BASE_G + LOW_G + RAISE_G (game)

```
┌─────────┬─────────┬─────────┬─────────┬─────────┐    ┌─────────┬─────────┬─────────┬─────────┬─────────┐
│F1      <│F2      >│F3      {│F4      }│F5       │    │        !│7        │8        │9        │-        │
│    Q    │    W    │    E    │    R    │    T    │    │    Y    │    U    │    I    │    O    │    P    │
├─────────┼─────────┼─────────┼─────────┼─────────┤    ├─────────┼─────────┼─────────┼─────────┼─────────┤
│F6      [│F7      ]│F8      (│F9      )│F10      │    │        ?│4       ←│5       ↓│6       ↑│0       →│
│    A    │    S    │    D    │    F    │    G    │    │    H    │    J    │    K    │    L    │   ' ⇧"  │
├─────────┼─────────┼─────────┼─────────┼─────────┤    ├─────────┼─────────┼─────────┼─────────┼─────────┤
│PrSc PrSc│        \│        /│F11     |│F12      │    │       ▶‖│1      |◀│2      ♪-│3      ♪+│=      ▶|│
│   ` ⇧~  │    Z    │    X    │    C    │    V    │    │    B    │    N    │    M    │   , ⇧;  │   . ⇧:  │
└─────────┴─────────┼─────────┼─────────┼─────────┤    ├─────────┼─────────┼─────────┼─────────┴─────────┘
                    │         │         │         │    │         │         │         │
                    │    ⇥    │   <L>   │    ␣    │    │    ↵    │  ␣/<R>  │   BASE  │
                    └─────────┴─────────┴─────────┘    └─────────┴─────────┴─────────┘
```

### ADJUST

```
┌─────────┬─────────┬─────────┬─────────┬─────────┐    ┌─────────┬─────────┬─────────┬─────────┬─────────┐
│         │         │         │         │         │    │         │         │         │         │         │
│   BT 0  │   BT 1  │   BT 2  │   BT 3  │   BT 4  │    │         │         │         │         │         │
├─────────┼─────────┼─────────┼─────────┼─────────┤    ├─────────┼─────────┼─────────┼─────────┼─────────┤
│         │         │         │         │         │    │         │         │         │         │         │
│  BT clr │         │         │         │  USB/BT │    │  Studio │         │         │         │  BT clr │
├─────────┼─────────┼─────────┼─────────┼─────────┤    ├─────────┼─────────┼─────────┼─────────┼─────────┤
│         │         │         │         │         │    │         │         │         │         │         │
│   Boot  │  Reset  │         │         │BT clrAll│    │         │         │         │  Reset  │   Boot  │
└─────────┴─────────┼─────────┼─────────┼─────────┤    ├─────────┼─────────┼─────────┼─────────┴─────────┘
                    │         │         │         │    │         │         │         │
                    │         │  (held) │         │    │         │  (held) │         │
                    └─────────┴─────────┴─────────┘    └─────────┴─────────┴─────────┘
```

## Behaviors

- **Home-row mods** (`MAKE_HRM`): balanced hold-tap, tapping term 280 ms, quick-tap 175 ms, require-prior-idle 150 ms, hold only triggers with a key on the other hand or a thumb.
- **Combos** (BASE only): Q+W Esc, W+E Backspace, E+R Delete; U+I left click, I+O right click, O+P middle click. Timeout 38 ms, idle 150 ms.
- **Mod-morphs**: `,` with Shift sends `;`, `.` with Shift sends `:`.
- **Tap-dance** `td_game` (right outer thumb): hold = LOWER, double-tap = switch to BASE_G (200 ms).
- **Sticky Shift** on the left inner thumb (`LH0`) in BASE.

## Not on the keyboard

`@ # $ % ^ & * + _` have no key (removed 2026-12-20, user). Every other ASCII symbol is on exactly one key (the game layers repeat it in the same place).
