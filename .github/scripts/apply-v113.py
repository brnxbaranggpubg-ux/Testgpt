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
print("Prepared BAROX VS v113 module polish build.")
