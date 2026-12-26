#!/usr/bin/env python3
"""Initial v113 module catalog integrity gate."""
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
print(f"MODULE CATALOG BASELINE: {len(ids)} unique registered IDs")
for module_id in ids:
    print(f"MODULE_ID: {module_id}")
print(f"CATALOG_SOURCE_BYTES: {catalog_path.stat().st_size}")
