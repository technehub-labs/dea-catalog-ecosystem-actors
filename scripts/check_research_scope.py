#!/usr/bin/env python3
"""Enforce approved research-scope authorization for candidate batches and dossiers.

This repository check validates declared bindings. It is not a substitute for
enterprise authority review or verification of private evidence access controls.
"""
import csv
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


def placeholder(value: str) -> bool:
    return not value or value.startswith("[") or value.lower() in {"unknown", "not approved", "none"}


def parse_date(value: str):
    match = re.search(r"\d{4}-\d{2}-\d{2}", value or "")
    if not match:
        return None
    try:
        return date.fromisoformat(match.group(0))
    except ValueError:
        return None


def effective_period(value: str):
    dates = re.findall(r"\d{4}-\d{2}-\d{2}", value or "")
    if len(dates) != 2:
        return None, None
    return parse_date(dates[0]), parse_date(dates[1])


def status_transition_allows(status: str, transition_value: str, research_date):
    if status == "approved":
        return True
    if status not in ALLOWED_STATUS or not research_date:
        return False
    transition = parse_date(transition_value)
    return bool(transition and transition <= date.today() and research_date < transition)

def date_within_period(research_date, period: str):
    start, end = effective_period(period)
    return bool(research_date and start and end and start <= end and start <= research_date <= end and research_date <= date.today())

def activity_is_permitted(activity: str, permitted: str):
    if placeholder(activity) or placeholder(permitted):
        return False
    allowed = {item.strip().lower() for item in permitted.split(";") if item.strip()}
    return activity.strip().lower() in allowed


def report(errors: list[str], path: Path, message: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def main() -> int:
    errors: list[str] = []
    scopes: dict[str, dict] = {}

    for path in sorted(SCOPE_ROOT.glob("*/README.md")) if SCOPE_ROOT.exists() else []:
        text = path.read_text(encoding="utf-8")
        scope_id = field(text, "Scope ID")
        status = field(text, "Status").lower()
        decision = field(text, "Decision").lower()
        enterprise = field(text, "Enterprise legal / operating name")
        period = field(text, "Effective from / until")
        start, end = effective_period(period)

        if placeholder(scope_id):
            report(errors, path, "missing Scope ID")
            continue
        if path.parent.name != scope_id:
            report(errors, path, "scope directory name must equal Scope ID")
        if status not in ALLOWED_STATUS:
            report(errors, path, f"invalid scope Status '{status}'")
        if status == "approved" and decision != "approved":
            report(errors, path, "current approved scope Status requires an approved Decision")
        if status in {"suspended", "expired", "withdrawn"}:
            transition = parse_date(field(text, "Status effective date"))
            if not transition:
                report(errors, path, "suspended, expired or withdrawn scope requires an ISO Status effective date")
            elif transition > date.today():
                report(errors, path, "scope Status effective date must not be in the future")
        if enterprise and "otchere inc" in enterprise.lower():
            report(errors, path, "OTCHERE Inc cannot be an actual enterprise subject")

        if decision == "approved":
            required = {
                "Version": field(text, "Version"),
                "Enterprise legal / operating name": enterprise,
                "Enterprise identity reference": field(text, "Enterprise identity reference"),
                "Accountable enterprise authority": field(text, "Accountable enterprise authority"),
                "Decision maker": field(text, "Decision maker"),
                "Decision date": field(text, "Decision date"),
                "Decision evidence": field(text, "Decision evidence"),
            }
            for label, value in required.items():
                if placeholder(value):
                    report(errors, path, f"approved scope has missing/placeholder {label}")
            if not start or not end:
                report(errors, path, "approved scope requires explicit ISO effective start and end dates")
            elif start > end:
                report(errors, path, "approved scope effective start date must not be after its end date")
            if status == "approved" and field(text, "Status effective date").lower() != "not applicable":
                report(errors, path, "approved scope Status effective date must be recorded as 'Not applicable'")

        if scope_id in scopes:
            report(errors, path, f"duplicate Scope ID '{scope_id}'")
        scopes[scope_id] = {
            "path": path.resolve(),
            "decision": decision,
            "enterprise": enterprise,
            "version": field(text, "Version"),
            "start": start,
            "end": end,
        }

    def validate_binding(document: str, path: Path, status_label: str):
        scope_id = field(document, "Approved research scope ID")
        scope_path = field(document, "Authorization record path")
        version = field(document, "Authorization version / commit")
        status = field(document, status_label).lower()
        enterprise = field(document, "Approved enterprise subject")
        research_date = parse_date(field(document, "Research date"))

        if any(placeholder(v) for v in (scope_id, scope_path, version, enterprise)):
            report(errors, path, "scope ID, authorization path, immutable version and enterprise subject are required")
            return scope_id, scope_path, version, enterprise, research_date
        if status != "approved":
            report(errors, path, f"{status_label} must be approved")
        if not research_date:
            report(errors, path, "Research date must be a valid YYYY-MM-DD date")

        scope_file = (ROOT / scope_path).resolve()
        try:
            scope_file.relative_to(SCOPE_ROOT.resolve())
        except ValueError:
            report(errors, path, "authorization record path must be inside contributions/research-scopes")
            return scope_id, scope_path, version, enterprise, research_date
        if not scope_file.is_file():
            report(errors, path, f"referenced authorization record does not exist: {scope_path}")
            return scope_id, scope_path, version, enterprise, research_date

        scope_text = scope_file.read_text(encoding="utf-8")
        scope = scopes.get(scope_id)
        if not scope or scope["path"] != scope_file:
            report(errors, path, "authorization path and scope ID do not resolve to the same registered scope")
        if field(scope_text, "Scope ID") != scope_id:
            report(errors, path, "referenced scope ID does not match scope record")
        if field(scope_text, "Decision").lower() != "approved":
            report(errors, path, "referenced scope has no approved decision")
        scope_status = field(scope_text, "Status").lower()
        transition_value = field(scope_text, "Status effective date")
        if not status_transition_allows(scope_status, transition_value, research_date):
            if scope_status not in ALLOWED_STATUS:
                report(errors, path, f"referenced scope has invalid current Status '{scope_status}'")
            elif scope_status == "approved":
                pass
            elif not parse_date(transition_value):
                report(errors, path, "non-approved scope status requires an ISO Status effective date")
            else:
                report(errors, path, f"research date is on/after scope status transition to '{scope_status}'")
        if field(scope_text, "Version") not in version:
            report(errors, path, "authorization version/commit does not identify the referenced scope version")
        if field(scope_text, "Enterprise legal / operating name").lower() != enterprise.lower():
            report(errors, path, "enterprise subject does not match approved scope")
        period = field(scope_text, "Effective from / until")
        start, end = effective_period(period)
        if not start or not end:
            report(errors, path, "referenced approved scope must have explicit effective start and end dates")
        elif not date_within_period(research_date, period):
            if research_date and research_date < start:
                report(errors, path, "research date precedes scope effective date")
            elif research_date and research_date > end:
                report(errors, path, "research date falls after scope expiry")
            elif research_date and research_date > date.today():
                report(errors, path, "research date must not be in the future")
            else:
                report(errors, path, "research date is invalid or outside the approved effective period")
        if status_label == "Scope status at research start":
            activity = field(document, "Research activity within approved scope")
            permitted = field(scope_text, "Permitted research activities")
            if not activity_is_permitted(activity, permitted):
                report(errors, path, "research activity must be explicitly covered by the approved scope's permitted research activities")
        return scope_id, scope_path, version, enterprise, research_date

    manifests = {}
    for path in sorted(CANDIDATE_ROOT.glob("*/BATCH-MANIFEST.md")) if CANDIDATE_ROOT.exists() else []:
        document = path.read_text(encoding="utf-8")
        binding = validate_binding(document, path, "Scope status at batch creation")
        manifests[path.parent.name] = binding

    if CANDIDATE_ROOT.exists():
        for inventory in sorted(CANDIDATE_ROOT.glob("*/candidate-inventory.csv")):
            with inventory.open(newline="", encoding="utf-8") as stream:
                rows = [row for row in csv.DictReader(stream) if any((value or "").strip() for value in row.values())]
            if rows and inventory.parent.name not in manifests:
                report(errors, inventory, "non-empty candidate inventory requires an approved BATCH-MANIFEST.md")

    dossiers = sorted(CANDIDATE_ROOT.glob("*/*/README.md")) if CANDIDATE_ROOT.exists() else []
    for path in dossiers:
        document = path.read_text(encoding="utf-8")
        binding = validate_binding(document, path, "Scope status at research start")
        manifest = manifests.get(path.parents[1].name)
        if not manifest:
            report(errors, path, "batch manifest is required before a candidate dossier")
        elif binding[:4] != manifest[:4] or binding[4] != manifest[4]:
            report(errors, path, "batch manifest authorization, enterprise subject and research date must match dossier")
        if re.search(r"\|\s*confidential\s*\|", document, re.IGNORECASE):
            report(errors, path, "confidential evidence is prohibited in public dossiers")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"OK: {len(scopes)} scope record(s), {len(manifests)} batch manifest(s), {len(dossiers)} candidate dossier(s); authorization and evidence gates satisfied")
    return 0


if __name__ == "__main__":
    sys.exit(main())
