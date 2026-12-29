#!/usr/bin/env python3
"""Check the local allocation receiver and immutable dependency manifest."""
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "id": "dea:catalog-ecosystem-actors",
    "name": "Ecosystem Actor",
    "abbreviation": "EA",
    "status": "draft",
    "metamodel_version": "1.0.0",
}
EXPECTED_MM = {
    "entity_id": "dea:entity-ecosystem-actor",
    "class_alias": "EA",
    "layer": "L1",
    "building_block": "L1-external-parties",
    "version": "v0.9.5",
}
EXPECTED_PINS = {
    "metamodel_pin": "1.0.0",
    "metamodel_commit": "8da4ebf96f9855a1a1571952f225aaba36951183",
    "root_model_pin": "v0.9.5",
    "root_model_commit": "07f11ff358453f155300a21047746c07d594213e",
    "metaframework_pin": "v2.8.0",
    "metaframework_commit": "607eef61a258c45eaf5d9365f4a83c35feb13593",
}

def main():
    pointer = yaml.safe_load((ROOT / "metamodel-pointer.yaml").read_text())
    pins = yaml.safe_load((ROOT / "dependencies.yaml").read_text())
    errors = [f"pointer.{k}: expected {v!r}, got {pointer.get(k)!r}" for k,v in EXPECTED.items() if pointer.get(k) != v]
    mm = pointer.get("metamodel") or {}
    errors += [f"metamodel.{k}: expected {v!r}, got {mm.get(k)!r}" for k,v in EXPECTED_MM.items() if mm.get(k) != v]
    errors += [f"dependencies.{k}: expected {v!r}, got {pins.get(k)!r}" for k,v in EXPECTED_PINS.items() if pins.get(k) != v]
    for key in ("metamodel_repo", "root_model", "viewer", "github"):
        if not (pointer.get("links") or {}).get(key):
            errors.append(f"links.{key} missing")
    if errors:
        print("\n".join("FAIL: " + e for e in errors))
        return 1
    print("OK: allocation receiver and immutable dependency pins are consistent")
    return 0

if __name__ == "__main__":
    sys.exit(main())
