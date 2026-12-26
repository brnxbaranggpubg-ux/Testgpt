#!/usr/bin/env python3
"""Static integrity and module UI regression audit for reconstructed BAROX VS source."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
src = root / "src/main/java"
catalog_path = src / "com/baroxvs/client/cosmetic/ModuleCatalog.java"
catalog = catalog_path.read_text(encoding="utf-8")
ids = re.findall(r'\b(?:toggle|styled|cycle)\("([a-z0-9_]+)"', catalog)
if len(ids) != 99 or len(set(ids)) != len(ids):
    raise SystemExit(f"Module catalog integrity failure: {len(ids)} entries, {len(set(ids))} unique")

module_defs = re.findall(r'(?:toggle|styled|cycle)\("[a-z0-9_]+",\s*"([^"]+)",\s*"([^"]*)"', catalog)
if len(module_defs) != len(ids) or any(not name.strip() or not desc.strip() for name, desc in module_defs):
    raise SystemExit("A registered module has a missing name or description")

java_files = sorted(src.rglob("*.java"))
unused = []
for module_id in ids:
    references = sum(
        path.read_text(encoding="utf-8").count('"' + module_id + '"')
        for path in java_files if path != catalog_path
    )
    if references == 0:
        unused.append(module_id)
if unused:
    raise SystemExit("Unreferenced registered module IDs: " + ", ".join(unused))

clickgui = (src / "com/baroxvs/client/gui/ModuleClickGuiScreen.java").read_text(encoding="utf-8")
settings = (src / "com/baroxvs/client/gui/ModuleSettingsScreen.java").read_text(encoding="utf-8")
assert "private String categoryMark(String category)" in clickgui
assert '"category_" + module.category()' in clickgui
assert 'childLabel += "  (+" + (children.size() - maxChildren) + ")"' in clickgui
assert "option.min() >= 0.0f && option.max() <= 1.0f" in settings
assert "LiquidGlassModuleUi.drawSurface(context, x, y + 1, w, compact ? 23 : 27" in settings
assert "LiquidGlassModuleUi.drawSurface(context, x, barY, w, 7, 4" in settings

print(f"MODULE AUDIT PASSED: {len(ids)} registered IDs; all names/descriptions populated.")
print(f"REFERENCE AUDIT PASSED: every registered ID is referenced outside ModuleCatalog ({len(java_files)} Java files).")

import json
lang_root = root / "src/main/resources/assets/baroxvs/lang"
locales = {
    name: json.loads((lang_root / name).read_text(encoding="utf-8"))
    for name in ("en_us.json", "de_de.json", "tr_tr.json")
}
base_keys = set(locales["en_us.json"])
for locale_name, values in locales.items():
    if set(values) != base_keys:
        raise SystemExit(f"Locale key parity failed for {locale_name}")
    if any(not isinstance(value, str) or not value.strip() for value in values.values()):
        raise SystemExit(f"Blank translation found in {locale_name}")
assert locales["en_us.json"]["baroxvs.module.meteor_shower"] != locales["en_us.json"]["baroxvs.module.sky_meteors"]
assert locales["tr_tr.json"]["baroxvs.module.meteor_shower"] != locales["tr_tr.json"]["baroxvs.module.sky_meteors"]
assert locales["de_de.json"]["baroxvs.module.meteor_shower"] != locales["de_de.json"]["baroxvs.module.sky_meteors"]
assert "Takımyıldız" in locales["tr_tr.json"]["baroxvs.module.sky_constellations"]
print(f"LOCALIZATION AUDIT PASSED: {len(base_keys)} keys across EN/DE/TR; overlapping names clarified.")

print("MODULE UI REGRESSION CHECKS PASSED: category badges, child overflow hint, Liquid Glass controls, and slider formatting.")
