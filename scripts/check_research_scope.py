#!/usr/bin/env python3
"""Enforce approved research-scope authorization for candidate dossiers.

This is a repository hygiene gate, not a substitute for enterprise authority review.
"""
from datetime import date
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SCOPE_ROOT = ROOT / "contributions" / "research-scopes"
CANDIDATE_ROOT = ROOT / "contributions" / "candidates"
ALLOWED_STATUS = {"draft", "proposed", "approved", "suspended", "expired", "withdrawn"}


def field(text: str, label: str) -> str:
    match = re.search(rf"^- {re.escape(label)}:\s*(.*?)\s*$", text, re.MULTILINE | re.IGNORECASE)
    return match.group(1).strip() if match else ""


def is_placeholder(value: str) -> bool:
    return not value or value.startswith("[") or value.lower() in {"unknown", "not approved", "none"}


def parse_date(value: str):
    value = value.strip()
    if not value or value.startswith("[") or value.lower() in {"unknown", "none", "not approved"}:
        return None
    match = re.search(r"\d{4}-\d{2}-\d{2}", value)
    if not match:
        return None
    try:
        return date.fromisoformat(match.group(0))
    except ValueError:
        return None


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def main() -> int:
    errors: list[str] = []
    scopes: dict[str, tuple[Path, str, str, date | None, date | None]] = {}

    if SCOPE_ROOT.exists():
        for path in sorted(SCOPE_ROOT.glob("*/README.md")):
            text = path.read_text(encoding="utf-8")
            scope_id = field(text, "Scope ID")
            status = field(text, "Status").lower()
            decision = field(text, "Decision").lower()
            if is_placeholder(scope_id):
                fail(f"{path.relative_to(ROOT)}: missing Scope ID", errors)
                continue
            if status not in ALLOWED_STATUS:
                fail(f"{path.relative_to(ROOT)}: invalid or missing scope Status '{status}'", errors)
            enterprise = field(text, "Enterprise legal / operating name")
            if enterprise and "otchere inc" in enterprise.lower():
                fail(f"{path.relative_to(ROOT)}: OTCHERE Inc cannot be an actual enterprise subject", errors)
            start_end = field(text, "Effective from / until")
            dates = re.findall(r"\d{4}-\d{2}-\d{2}", start_end)
            start = parse_date(dates[0]) if dates else None
            end = parse_date(dates[1]) if len(dates) > 1 else None
            if decision == "approved":
                required = {
                    "Scope version": field(text, "Version"),
                    "Enterprise legal / operating name": enterprise,
                    "Enterprise identity reference": field(text, "Enterprise identity reference"),
                    "Accountable enterprise authority": field(text, "Accountable enterprise authority"),
                    "Decision maker": field(text, "Decision maker"),
                    "Decision date": field(text, "Decision date"),
                    "Decision evidence": field(text, "Decision evidence"),
                }
                for label, value in required.items():
                    if is_placeholder(value):
                        fail(f"{path.relative_to(ROOT)}: approved scope has missing/placeholder {label}", errors)
                if not start:
                    fail(f"{path.relative_to(ROOT)}: approved scope requires an ISO effective start date", errors)
                if status == "approved" and not end and "until" not in start_end.lower():
                    fail(f"{path.relative_to(ROOT)}: approved scope requires an explicit end date or bounded 'until' value", errors)
            if scope_id in scopes:
                fail(f"{path.relative_to(ROOT)}: duplicate Scope ID '{scope_id}'", errors)
            scopes[scope_id] = (path, status, decision, start, end)

    dossier_paths = sorted(CANDIDATE_ROOT.glob("*/*/README.md")) if CANDIDATE_ROOT.exists() else []
    for path in dossier_paths:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        scope_id = field(text, "Approved research scope ID")
        scope_path_value = field(text, "Authorization record path")
        scope_version = field(text, "Authorization version / commit")
        status_at_start = field(text, "Scope status at research start").lower()
        research_date = parse_date(field(text, "Research date"))
        if is_placeholder(scope_id) or is_placeholder(scope_path_value) or is_placeholder(scope_version):
            fail(f"{rel}: dossier must identify scope ID, authorization path and immutable version/commit", errors)
            continue
        if status_at_start != "approved":
            fail(f"{rel}: scope status at research start must be approved", errors)
        if not research_date:
            fail(f"{rel}: Research date must be a valid YYYY-MM-DD date", errors)
        batch_manifest = path.parents[1] / "BATCH-MANIFEST.md"
        if not batch_manifest.is_file():
            fail(f"{rel}: batch manifest is required at {batch_manifest.relative_to(ROOT)}", errors)
        else:
            batch_text = batch_manifest.read_text(encoding="utf-8")
            if field(batch_text, "Approved research scope ID") != scope_id:
                fail(f"{rel}: batch manifest scope ID does not match dossier", errors)
            if field(batch_text, "Scope status at batch creation").lower() != "approved":
                fail(f"{rel}: batch manifest must record approved scope status", errors)
            if field(batch_text, "Research date") != field(text, "Research date"):
                fail(f"{rel}: batch and dossier research dates must match", errors)
            if field(batch_text, "Authorization record path") != scope_path_value:
                fail(f"{rel}: batch manifest authorization path does not match dossier", errors)
            if field(batch_text, "Authorization version / commit") != scope_version:
                fail(f"{rel}: batch manifest authorization version does not match dossier", errors)
            if field(batch_text, "Approved enterprise subject").lower() != field(text, "Approved enterprise subject").lower():
                fail(f"{rel}: batch and dossier enterprise subjects must match", errors)
        scope_file = (ROOT / scope_path_value).resolve()
        try:
            scope_file.relative_to(SCOPE_ROOT.resolve())
        except ValueError:
            fail(f"{rel}: authorization record path must be inside contributions/research-scopes", errors)
            continue
        if not scope_file.is_file():
            fail(f"{rel}: referenced authorization record does not exist: {scope_path_value}", errors)
            continue
        scope_text = scope_file.read_text(encoding="utf-8")
        actual_scope_id = field(scope_text, "Scope ID")
        decision = field(scope_text, "Decision").lower()
        start_end = field(scope_text, "Effective from / until")
        dates = re.findall(r"\d{4}-\d{2}-\d{2}", start_end)
        start = parse_date(dates[0]) if dates else None
        end = parse_date(dates[1]) if len(dates) > 1 else None
        if actual_scope_id != scope_id:
            fail(f"{rel}: referenced scope ID does not match scope record", errors)
        if decision != "approved":
            fail(f"{rel}: referenced scope has no approved decision", errors)
        if scope_version and field(scope_text, "Version") not in scope_version:
            fail(f"{rel}: authorization version/commit does not identify the referenced scope version", errors)
        if field(scope_text, "Enterprise legal / operating name").lower() != field(text, "Approved enterprise subject").lower():
            fail(f"{rel}: dossier enterprise subject does not match approved scope", errors)
        if research_date and start and research_date < start:
            fail(f"{rel}: research date precedes scope effective date", errors)
        if research_date and end and research_date > end:
            fail(f"{rel}: research date falls after scope expiry", errors)
        if re.search(r"\|\s*confidential\s*\|", text, re.IGNORECASE):
            fail(f"{rel}: confidential evidence is prohibited in public dossiers", errors)

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"OK: {len(scopes)} scope record(s), {len(dossier_paths)} candidate dossier(s); authorization and public-evidence gates satisfied")
    return 0


if __name__ == "__main__":
    sys.exit(main())
