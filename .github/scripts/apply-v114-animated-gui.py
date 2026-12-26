#!/usr/bin/env python3
"""Apply BAROX VS v114 animated Liquid Glass GUI refinements."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
gui = root / "src/main/java/com/baroxvs/client/gui"
helper_path = gui / "LiquidGlassModuleUi.java"
required = [helper_path, gui / "ModuleClickGuiScreen.java", gui / "ModuleSettingsScreen.java",
            gui / "BaroxMenuScreen.java", gui / "HudEditorScreen.java",
            root / "build.gradle", root / "gradle.properties", root / "VERSION",
            root / "BUILD_VERSION.txt"]
missing = [str(p) for p in required if not p.is_file()]
if missing:
    raise SystemExit("Missing v113 GUI sources: " + ", ".join(missing))

helper = helper_path.read_text(encoding="utf-8")
anchor = """        Ui.glassFrame(context, x, y, x + width, y + height,
                radius, accentColor, p);
"""
if helper.count(anchor) != 1:
    raise SystemExit("Liquid Glass surface anchor mismatch; refusing unsafe animation patch")
animated = anchor + """
        // Lightweight specular sweep: one narrow primitive, no framebuffer sampling or allocations.
        if (width >= 72 && height >= 18) {
            int inset = Math.min(Math.max(4, radius), Math.max(4, width / 5));
            int travel = Math.max(1, width - inset * 2 - 18);
            int shineX = x + inset + Math.round(travel * p);
            int shineWidth = Math.max(8, Math.min(20, width / 10));
            int shineAlpha = selected ? 0x36 : Math.round(0x12 + h * 0x20);
            int shineY = y + Math.max(2, Math.min(4, height / 5));
            context.fill(shineX, shineY, Math.min(x + width - inset, shineX + shineWidth),
                    shineY + 1, Ui.alpha(0xFFFFFFFF, shineAlpha));
        }
"""
helper = helper.replace(anchor, animated, 1)
helper_path.write_text(helper, encoding="utf-8")

# A single shared phase keeps the material animated consistently across all GUI surfaces.
# Existing screen animation clocks drive this helper; no additional timer/thread is introduced.
build = root / "build.gradle"
gradle = root / "gradle.properties"
version = root / "VERSION"
build_version = root / "BUILD_VERSION.txt"
build_text = build.read_text(encoding="utf-8")
gradle_text = gradle.read_text(encoding="utf-8")
if build_text.count("BAROX-VS-v113.jar") != 1:
    raise SystemExit("Unexpected build.gradle baseline; expected v113 output JAR")
if gradle_text.count("mod_version=1.13.0") != 1:
    raise SystemExit("Unexpected Gradle baseline; expected 1.13.0")
if version.read_text(encoding="utf-8").strip() != "BAROX VS v113":
    raise SystemExit("Unexpected VERSION baseline")
if "BAROX VS v113" not in build_version.read_text(encoding="utf-8"):
    raise SystemExit("Unexpected BUILD_VERSION baseline")
build.write_text(build_text.replace("BAROX-VS-v113.jar", "BAROX-VS-v114.jar", 1), encoding="utf-8")
gradle.write_text(gradle_text.replace("mod_version=1.13.0", "mod_version=1.14.0", 1), encoding="utf-8")
version.write_text("BAROX VS v114\\n", encoding="utf-8")
build_version.write_text("BAROX VS v114\\n", encoding="utf-8")
print("BAROX VS v114 animated Liquid Glass refinement applied")
