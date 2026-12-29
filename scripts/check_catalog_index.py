#!/usr/bin/env python3
"""Validate generated CATALOG.yaml against the canonical index schema."""
import json
from pathlib import Path
import sys
import yaml
from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parents[1]
def main():
    payload = yaml.safe_load((ROOT / "CATALOG.yaml").read_text())
    schema = json.loads((ROOT / "catalog-index-schema/catalog-index-schema.json").read_text())
    errors = sorted(Draft7Validator(schema).iter_errors(payload), key=lambda e: list(map(str,e.absolute_path)))
    if errors:
        for error in errors:
            print(f"FAIL: {list(error.absolute_path)}: {error.message}")
        return 1
    catalog = payload["catalog"]
    if catalog["counts"]["entities"] != len(catalog["entities"]):
        print("FAIL: catalog entity count does not match index")
        return 1
    if catalog["entities"] or any(catalog["counts"][k] for k in ("research_files","candidates","canonical","retired")):
        print("FAIL: CR-EA-CAT-02 requires an empty catalogue")
        return 1
    print("OK: CATALOG.yaml validates; zero entities and zero population counts")
    return 0
if __name__ == "__main__":
    sys.exit(main())
