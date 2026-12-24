#!/usr/bin/env python3
"""Draw the wiki's keymap pictures (wiki/img/*.svg) from the working tree's config/crosses.keymap.

Reuses the drawing helpers of sysup's keymap-widget (~/.local/bin/keymap-widget): same style as the
desktop widget, all layers of a group on one keyboard (middle, top left in green, top right in yellow).
Needs keymap-drawer (`keymap`) on PATH. Run from anywhere: scripts/draw-wiki.py
"""
import json
import re
import subprocess
import tempfile
from importlib.machinery import SourceFileLoader
from pathlib import Path

kw = SourceFileLoader("keymap_widget", str(Path.home() / ".local/bin/keymap-widget")).load_module()
ROOT = Path(__file__).resolve().parent.parent
CFG = ROOT / "config"
OUT = ROOT / "wiki" / "img"
# picture -> keymap display-names: middle, top left, top right
# ADJUST bindings keymap-drawer leaves raw and too long for a key
LABELS = {"&bootloader": "Boot", "&sys_reset": "Reset", "&studio_unlock": "Studio",
          "&bt BT_CLR_ALL": {"t": "BT", "h": "clear all"}, "&bt BT_CLR": {"t": "BT", "h": "clear"},
          "&out OUT_TOG": "USB/BT"}
PICTURES = {"main": ["qwerty", "-1", "+1"], "game": ["game", "game -1", "game +1"], "adjust": ["adjust"]}


def draw(layers, conf, tmp):
    parsed = kw.run("keymap", "-c", str(conf), "parse", "-z", str(CFG / "crosses.keymap"))
    parsed = re.sub(r"&(?:td_|mkp |kp_)(\w+)", r"\1", parsed)
    parsed = kw.overlay(kw.symbols(kw.layer_holds(parsed)), layers)
    (tmp / "km.yaml").write_text(parsed)
    info = tmp / "info.json"
    info.write_text(json.dumps(kw.close_split(json.loads((CFG / "info.json").read_text()))))
    svg = kw.run("keymap", "-c", str(conf), "draw", str(tmp / "km.yaml"), "-j", str(info), "-s", layers[0])
    return kw.card(svg)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        conf = tmp / "config.json"
        conf.write_text(json.dumps({"parse_config": {"zmk_additional_includes": kw.helpers_include(CFG),
                                                     "raw_binding_map": LABELS},
                                    "draw_config": {"svg_extra_style": kw.css(), "outer_pad_h": 24, "outer_pad_w": 20,
                                                    "glyph_tap_size": 20, "glyph_hold_size": 15,
                                                    "glyph_shifted_size": 13}}))
        for name, layers in PICTURES.items():
            (OUT / f"{name}.svg").write_text(draw(layers, conf, tmp))
            print(OUT / f"{name}.svg")


if __name__ == "__main__":
    main()
