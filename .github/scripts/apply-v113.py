#!/usr/bin/env python3
"""Prepare the reconstructed v112 project for the v113 module polish build."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
required = [
    root / "build.gradle",
    root / "gradle.properties",
    root / "VERSION",
    root / "BUILD_VERSION.txt",
    root / "src/main/java/com/baroxvs/client/cosmetic/ModuleCatalog.java",
]
missing = [str(path) for path in required if not path.is_file()]
if missing:
    raise SystemExit("Missing required v112 project files: " + ", ".join(missing))

build, gradle, version, build_version, catalog = required
build_text = build.read_text(encoding="utf-8")
gradle_text = gradle.read_text(encoding="utf-8")
if "BAROX-VS-v112.jar" not in build_text:
    raise SystemExit("Unexpected build.gradle baseline; expected v112")
if "mod_version=1.12.0" not in gradle_text:
    raise SystemExit("Unexpected Gradle version baseline; expected 1.12.0")
if version.read_text(encoding="utf-8").strip() != "BAROX VS v112":
    raise SystemExit("Unexpected VERSION baseline")
if "BAROX VS v112" not in build_version.read_text(encoding="utf-8"):
    raise SystemExit("Unexpected BUILD_VERSION baseline")

build.write_text(build_text.replace("BAROX-VS-v112.jar", "BAROX-VS-v113.jar"), encoding="utf-8")
gradle.write_text(gradle_text.replace("mod_version=1.12.0", "mod_version=1.13.0"), encoding="utf-8")
version.write_text("BAROX VS v113\n", encoding="utf-8")
build_version.write_text(build_version.read_text(encoding="utf-8").replace("BAROX VS v112", "BAROX VS v113"), encoding="utf-8")

# Apply the shared module-card visual system and targeted UI correctness fixes.
def replace_once(path, old, new, label):
    source_path = root / path
    source = source_path.read_text(encoding="utf-8")
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected exactly one source match in {path}, found {count}")
    source_path.write_text(source.replace(old, new, 1), encoding="utf-8")

replace_once(
    "src/main/java/com/baroxvs/client/gui/ModuleClickGuiScreen.java",
    """ * BAROX modular ClickGUI. A clean, dark desktop-style module browser with a category rail,
 * searchable module list and a separate inspector. This screen deliberately uses flat,
 * opaque surfaces; it does not call the Liquid Glass material helpers.""",
    """ * BAROX modular ClickGUI with a category rail, searchable module list, Liquid Glass
 * module surfaces and a separate inspector. Shared material helpers stay shader-free
 * and use DrawContext primitives for reliable desktop and mobile rendering.""",
    "update ClickGUI architecture documentation",
)
replace_once(
    "src/main/java/com/baroxvs/client/gui/ModuleClickGuiScreen.java",
    """        int titleX = x + s(11);
        int stateW = s(34);""",
    """        int badgeSize = s(18);
        int badgeX = x + s(7);
        int badgeY = y + (h - badgeSize) / 2;
        LiquidGlassModuleUi.drawSurface(c, badgeX, badgeY, badgeSize, badgeSize, s(6),
                theme.primary(), theme.secondary(), "category_" + module.category(), selected,
                amount * 0.55f, animationTime * 0.10f);
        Ui.textCentered(c, textRenderer, categoryMark(module.category()),
                badgeX + badgeSize / 2, badgeY + s(5), theme.primary(), textScale * 0.58f, true);

        int titleX = badgeX + badgeSize + s(7);
        int stateW = s(34);""",
    "add category identity badges to all module rows",
)
replace_once(
    "src/main/java/com/baroxvs/client/gui/ModuleClickGuiScreen.java",
    """    private boolean isEnabled(ModuleCatalog.Module module) {""",
    """    private String categoryMark(String category) {
        return switch (category) {
            case ModuleCatalog.EFFECTS -> "E";
            case ModuleCatalog.TRAILS -> "T";
            case ModuleCatalog.COSMETICS -> "C";
            case ModuleCatalog.HUD -> "H";
            default -> "M";
        };
    }

    private boolean isEnabled(ModuleCatalog.Module module) {""",
    "add category badge labels",
)
replace_once(
    "src/main/java/com/baroxvs/client/gui/ModuleClickGuiScreen.java",
    """            Ui.text(c, textRenderer, L10n.tr("clickgui.submodules"), x, childTitleY,
                    MUTED, textScale * 0.63f, true);
            int childY = childTitleY + s(17);
            int childH = s(24);
            int maxChildren = Math.min(5, children.size());""",
    """            int childH = s(24);
            int maxChildren = Math.min(5, children.size());
            String childLabel = L10n.tr("clickgui.submodules");
            if (children.size() > maxChildren) childLabel += "  (+" + (children.size() - maxChildren) + ")";
            Ui.text(c, textRenderer, childLabel, x, childTitleY,
                    MUTED, textScale * 0.63f, true);
            int childY = childTitleY + s(17);""",
    "show hidden child-setting count in inspector",
)
replace_once(
    "src/main/java/com/baroxvs/client/gui/ModuleSettingsScreen.java",
    """                Ui.flatPanel(context, x, y + 1, x + w, y + (compact ? 23 : 27), 10,
                        enabled ? Ui.alpha(theme.primary(), 0x3C) : 0x75202E38,
                        Ui.alpha(theme.primary(), enabled ? 0x8A : 0x38));""",
    """                LiquidGlassModuleUi.drawSurface(context, x, y + 1, w, compact ? 23 : 27, 10,
                        theme.primary(), theme.secondary(), child.id(), enabled, 0f,
                        (System.currentTimeMillis() % 11000L) / 11000.0f);""",
    "unify child toggles with Liquid Glass surfaces",
)
replace_once(
    "src/main/java/com/baroxvs/client/gui/ModuleSettingsScreen.java",
    """        String display = option.key().toLowerCase(Locale.ROOT).contains("hue")
                ? Math.round(value * 360f) + "°"
                : (option.max() <= 1.0f ? Math.round(value * 100f) + "%" : String.format(Locale.ROOT, "%.2f", value));""",
    """        String display = option.key().toLowerCase(Locale.ROOT).contains("hue")
                ? Math.round(value * 360f) + "°"
                : (option.min() >= 0.0f && option.max() <= 1.0f
                    ? Math.round(value * 100f) + "%" : String.format(Locale.ROOT, "%.2f", value));""",
    "fix negative-range slider value formatting",
)
replace_once(
    "src/main/java/com/baroxvs/client/gui/ModuleSettingsScreen.java",
    """        Ui.flatPanel(context, x, barY, x + w, barY + 7, 4, 0xA51A2B3A,
                Ui.alpha(theme.primary(), 0x48));""",
    """        LiquidGlassModuleUi.drawSurface(context, x, barY, w, 7, 4,
                theme.primary(), theme.secondary(), "settings_slider_track", false, 0f,
                (System.currentTimeMillis() % 11000L) / 11000.0f);""",
    "unify slider tracks with Liquid Glass surfaces",
)

print("Prepared BAROX VS v113 module polish build.")
