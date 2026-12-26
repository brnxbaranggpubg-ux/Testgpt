#!/usr/bin/env python3
"""Prepare the reconstructed v111 project for the v112 audit build."""
from pathlib import Path
import json
import sys

root = Path(sys.argv[1])
required = [
    root / "build.gradle",
    root / "gradle.properties",
    root / "VERSION",
    root / "BUILD_VERSION.txt",
    root / "src/main/resources/fabric.mod.json",
]
missing = [str(p) for p in required if not p.is_file()]
if missing:
    raise SystemExit("Missing required v111 project files: " + ", ".join(missing))

build, gradle, version, build_version, metadata_path = required
build_text = build.read_text(encoding="utf-8")
gradle_text = gradle.read_text(encoding="utf-8")
version_text = version.read_text(encoding="utf-8")
build_version_text = build_version.read_text(encoding="utf-8")
metadata = json.loads(metadata_path.read_text(encoding="utf-8"))

if "BAROX-VS-v111.jar" not in build_text:
    raise SystemExit("Unexpected build.gradle baseline; expected v111 output name")
if "mod_version=1.11.0" not in gradle_text:
    raise SystemExit("Unexpected gradle.properties baseline; expected 1.11.0")
if version_text.strip() != "BAROX VS v111":
    raise SystemExit("Unexpected VERSION baseline")
if "BAROX VS v111" not in build_version_text:
    raise SystemExit("Unexpected BUILD_VERSION baseline")
if metadata.get("id") != "baroxvs" or metadata.get("version") != "${version}":
    raise SystemExit("Unexpected Fabric metadata baseline: " + repr(metadata.get("id")) + "/" + repr(metadata.get("version")) + "; Gradle must expand the version placeholder")

# Route config migration and recovery messages through Minecraft's SLF4J logger.
config_source_path = root / "src/main/java/com/baroxvs/client/config/BaroxConfig.java"
config_source = config_source_path.read_text(encoding="utf-8")
class_marker = "public final class BaroxConfig {"
if class_marker not in config_source:
    raise SystemExit("Unexpected BaroxConfig class declaration")
if "private static final org.slf4j.Logger LOGGER" not in config_source:
    config_source = config_source.replace(
        class_marker,
        class_marker + '\\n    private static final org.slf4j.Logger LOGGER = org.slf4j.LoggerFactory.getLogger("BAROX VS");',
        1,
    )
migration_message = 'System.out.println("[BAROX VS] Migrated existing settings to config/baroxvs/config.json");'
if migration_message not in config_source:
    raise SystemExit("Expected config migration console message was not found")
config_source = config_source.replace(
    migration_message,
    'LOGGER.info("Migrated existing settings to config/baroxvs/config.json");',
    1,
)
config_source = config_source.replace("System.err.println(", "LOGGER.warn(")
config_source_path.write_text(config_source, encoding="utf-8")

build.write_text(build_text.replace("BAROX-VS-v111.jar", "BAROX-VS-v112.jar"), encoding="utf-8")
gradle.write_text(gradle_text.replace("mod_version=1.11.0", "mod_version=1.12.0"), encoding="utf-8")
version.write_text("BAROX VS v112\n", encoding="utf-8")
build_version.write_text(build_version_text.replace("BAROX VS v111", "BAROX VS v112"), encoding="utf-8")
print("Prepared BAROX VS v112 audit build.")
