#!/usr/bin/env python3
"""Deterministically generate CATALOG.yaml from pointer and catalogue tree."""
import argparse
from pathlib import Path
import subprocess
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    pointer = yaml.safe_load((ROOT / "metamodel-pointer.yaml").read_text())
    entities = ROOT / "entities" / "v1-alpha"
    # This foundation release intentionally admits no records.
    record_files = sorted(p for p in entities.rglob("*.yaml") if p.is_file())
    if record_files:
        print("FAIL: CR-EA-CAT-02 is an empty-catalogue qualification; record admission requires a separate CR")
        return 1
    try:
        repository = subprocess.run(["git","config","--get","remote.origin.url"],cwd=ROOT,capture_output=True,text=True,check=True).stdout.strip()
    except Exception:
        repository = "https://github.com/technehub-labs/dea-catalog-ecosystem-actors"
    if repository.startswith("git@github.com:"):
        repository = "https://github.com/" + repository[len("git@github.com:"):]
    repository = repository.removesuffix(".git")
    cross = {
        "classifications": "classifications/",
        "schemas": "schemas/",
        "validators": "scripts/",
        "contributions_queue": "contributions/",
        "change_requests": "change-requests/",
    }
    payload = {"catalog": {
        "id": pointer["id"], "name": pointer["name"], "abbreviation": pointer["abbreviation"],
        "version": pointer["version"], "status": pointer["status"],
        "metamodel_version": pointer["metamodel_version"], "description": pointer["description"].strip(),
        "repository": repository, "owner": pointer["owner"], "entities": [],
        "cross_cutting": cross,
        "counts": {"entities": 0, "research_files": 0, "candidates": 0, "canonical": 0, "retired": 0, "open_change_requests": 0},
        "research_registers": [],
    }}
    rendered = yaml.safe_dump(payload, sort_keys=False, allow_unicode=True)
    output = ROOT / "CATALOG.yaml"
    if args.check:
        if not output.exists() or output.read_text() != rendered:
            print("FAIL: CATALOG.yaml is stale; run python scripts/regenerate_catalog.py")
            return 1
        print("OK: CATALOG.yaml is current")
        return 0
    output.write_text(rendered)
    print("Generated CATALOG.yaml (0 records)")
    return 0
if __name__ == "__main__":
    sys.exit(main())
