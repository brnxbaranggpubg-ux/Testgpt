#!/usr/bin/env python3
"""Regression checks for the v114 animated GUI patch."""
from pathlib import Path
import re, sys

root = Path(sys.argv[1])
src = root / "src/main/java"
helper = (src / "com/baroxvs/client/gui/LiquidGlassModuleUi.java").read_text(encoding="utf-8")
assert "Lightweight specular sweep" in helper
assert "shineX" in helper and "shineAlpha" in helper
assert "Thread(" not in helper and "new Timer" not in helper

catalog = (src / "com/baroxvs/client/cosmetic/ModuleCatalog.java").read_text(encoding="utf-8")
ids = re.findall(r'\\b(?:toggle|styled|cycle)\\("([a-z0-9_]+)"', catalog)
assert len(ids) == 99 and len(set(ids)) == 99, f"Module ID regression: {len(ids)} total / {len(set(ids))} unique"

for name in ("ModuleClickGuiScreen.java", "ModuleSettingsScreen.java", "BaroxMenuScreen.java", "HudEditorScreen.java"):
    assert (src / "com/baroxvs/client/gui" / name).is_file(), f"Missing generated GUI source: {name}"

build = (root / "build.gradle").read_text(encoding="utf-8")
props = (root / "gradle.properties").read_text(encoding="utf-8")
assert "BAROX-VS-v114.jar" in build
assert "mod_version=1.14.0" in props
assert (root / "VERSION").read_text(encoding="utf-8").strip() == "BAROX VS v114"

print("v114 GUI animation and module-preservation checks passed.")
