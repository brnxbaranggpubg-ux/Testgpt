#!/usr/bin/env python3
"""Static integrity and regression audit for reconstructed BAROX VS source."""
from pathlib import Path
import json
import re
import sys

root = Path(sys.argv[1])
src = root / "src/main/java"
resources = root / "src/main/resources"
assert src.is_dir(), "Java source tree is missing"
assert resources.is_dir(), "Resource tree is missing"
java_files = sorted(src.rglob("*.java"))
assert java_files, "No Java sources were reconstructed"

package_errors = []
for path in java_files:
    source = path.read_text(encoding="utf-8")
    match = re.search(r"^\s*package\s+([\w.]+)\s*;", source, re.M)
    if not match:
        package_errors.append(f"{path}: missing package declaration")
        continue
    expected = Path(*match.group(1).split("."))
    actual = path.parent.relative_to(src)
    if expected != actual:
        package_errors.append(f"{path}: package {match.group(1)} != {actual}")
assert not package_errors, "\n".join(package_errors[:30])

catalog_path = src / "com/baroxvs/client/cosmetic/ModuleCatalog.java"
assert catalog_path.is_file(), "ModuleCatalog.java missing"
catalog = catalog_path.read_text(encoding="utf-8")
module_ids = re.findall(r'\b(?:toggle|styled|cycle)\("([a-z0-9_]+)"', catalog)
assert len(module_ids) == 99, f"Expected 99 registered modules, found {len(module_ids)}"
duplicates = sorted({item for item in module_ids if module_ids.count(item) > 1})
assert not duplicates, "Duplicate module IDs: " + ", ".join(duplicates)

lang_dir = resources / "assets/baroxvs/lang"
locale_names = ("en_us.json", "de_de.json", "tr_tr.json")
locales = {name: json.loads((lang_dir / name).read_text(encoding="utf-8")) for name in locale_names}
base_keys = set(locales["en_us.json"])
assert base_keys, "English locale is empty"
for name, values in locales.items():
    missing = sorted(base_keys - set(values))
    extra = sorted(set(values) - base_keys)
    assert not missing and not extra, f"{name}: locale key mismatch; missing={missing[:10]}, extra={extra[:10]}"
    blank = [key for key, value in values.items() if not isinstance(value, str) or not value.strip()]
    assert not blank, f"{name}: blank/non-string translations: {blank[:10]}"

fabric = json.loads((resources / "fabric.mod.json").read_text(encoding="utf-8"))
assert fabric.get("id") == "baroxvs", f"Unexpected mod id: {fabric.get('id')}"
assert fabric.get("version") == "1.12.0", f"Expected v112 metadata, got {fabric.get('version')}"
assert fabric.get("depends", {}).get("minecraft") == "1.21.4", "Minecraft target changed unexpectedly"
mixin_files = fabric.get("mixins", [])
assert mixin_files, "No mixin config declared"
for item in mixin_files:
    config_name = item if isinstance(item, str) else item.get("config")
    assert config_name, f"Invalid mixin declaration: {item}"
    config_path = resources / config_name
    config = json.loads(config_path.read_text(encoding="utf-8"))
    package = config.get("package", "")
    for section in ("mixins", "client", "server"):
        for class_name in config.get(section, []) or []:
            java_path = src / Path(*((package + "." + class_name).split(".")).__str__().split("/"))
            java_path = java_path.with_suffix(".java")
            assert java_path.is_file(), f"Mixin source missing: {java_path}"

required_sources = [
    "com/baroxvs/client/BaroxVsClient.java",
    "com/baroxvs/client/gui/BaroxMenuScreen.java",
    "com/baroxvs/client/gui/ModuleClickGuiScreen.java",
    "com/baroxvs/client/gui/ModuleSettingsScreen.java",
    "com/baroxvs/client/gui/HudEditorScreen.java",
    "com/baroxvs/client/gui/LiquidGlassModuleUi.java",
    "com/baroxvs/client/hud/HudRenderer.java",
    "com/baroxvs/client/cosmetic/CosmeticEngine.java",
    "com/baroxvs/client/render/SkyboxEngine.java",
    "com/baroxvs/client/config/BaroxConfig.java",
]
for relative in required_sources:
    assert (src / relative).is_file(), f"Required source missing: {relative}"

class_owners = {}
for path in java_files:
    source = path.read_text(encoding="utf-8")
    package = re.search(r"^\s*package\s+([\w.]+)\s*;", source, re.M)
    classes = re.findall(r"\b(?:public\s+)?(?:final\s+|abstract\s+)?class\s+(\w+)", source)
    for name in classes:
        fqcn = (package.group(1) + "." if package else "") + name
        class_owners.setdefault(fqcn, []).append(str(path))
duplicates = {name: owners for name, owners in class_owners.items() if len(owners) > 1}
assert not duplicates, "Duplicate class declarations: " + repr(duplicates)

warning_patterns = {
    "TODO/FIXME": re.compile(r"\b(?:TODO|FIXME)\b"),
    "debug output": re.compile(r"\b(?:System\.out\.print|printStackTrace\s*\()"),
}
for label, pattern in warning_patterns.items():
    matches = [(str(path.relative_to(root)), line_no)
               for path in java_files
               for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
               if pattern.search(line)]
    print(f"AUDIT WARNING {label}: {len(matches)} occurrence(s)")
    for path, line_no in matches[:12]:
        print(f"  {path}:{line_no}")

print(f"STATIC AUDIT PASSED: {len(java_files)} Java files, {len(module_ids)} unique modules, {len(base_keys)} locale keys, {len(mixin_files)} mixin config(s).")
