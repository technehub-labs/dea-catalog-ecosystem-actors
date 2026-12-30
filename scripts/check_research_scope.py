#!/usr/bin/env python3
"""Validate enterprise scopes and independent public-source research programmes.

The public-source route authorizes only a bounded public research method. It
does not imply authority from, or representation of, any researched enterprise.
"""
import csv
from datetime import date
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SCOPE_ROOT = ROOT / "contributions" / "research-scopes"
PROGRAMME_ROOT = ROOT / "contributions" / "research-programmes"
CANDIDATE_ROOT = ROOT / "contributions" / "candidates"
ALLOWED_STATUS = {"draft", "proposed", "approved", "suspended", "expired", "withdrawn"}
PUBLIC_PROGRAMME_STATUSES = {"active", "suspended", "closed"}


def field(text: str, label: str) -> str:
    match = re.search(rf"^- {re.escape(label)}:\s*(.*?)\s*$", text, re.MULTILINE | re.IGNORECASE)
    return match.group(1).strip() if match else ""


def placeholder(value: str) -> bool:
    return not value or value.startswith("[") or value.lower() in {"unknown", "not approved", "none", "not applicable", "n/a"}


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


def status_transition_allows(status: str, transition_value: str, research_date):
    if status == "approved":
        return True
    if status not in ALLOWED_STATUS or not research_date:
        return False
    transition = parse_date(transition_value)
    return bool(transition and transition <= date.today() and research_date < transition)


def main() -> int:
    errors: list[str] = []
    scopes: dict[str, dict] = {}
    programmes: dict[str, dict] = {}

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
        scopes[scope_id] = {"path": path.resolve(), "decision": decision}

    for path in sorted(PROGRAMME_ROOT.glob("*/README.md")) if PROGRAMME_ROOT.exists() else []:
        text = path.read_text(encoding="utf-8")
        programme_id = field(text, "Programme ID")
        status = field(text, "Status").lower()
        version = field(text, "Version")
        start, end = effective_period(field(text, "Effective from / until"))
        if placeholder(programme_id):
            report(errors, path, "missing Programme ID")
            continue
        if path.parent.name != programme_id:
            report(errors, path, "programme directory name must equal Programme ID")
        if status not in PUBLIC_PROGRAMME_STATUSES:
            report(errors, path, f"invalid public research programme Status '{status}'")
        if placeholder(version):
            report(errors, path, "programme Version is required")
        if not start or not end or start > end:
            report(errors, path, "programme requires explicit valid effective start and end dates")
        if placeholder(field(text, "Authorized by")):
            report(errors, path, "programme Authorized by is required")
        if placeholder(field(text, "Authorization reference")):
            report(errors, path, "programme Authorization reference is required")
        if field(text, "Research mode").lower() != "public-source-independent":
            report(errors, path, "programme Research mode must be public-source-independent")
        source_classes = field(text, "Permitted source classes").lower()
        if "public" not in source_classes or "restricted" in source_classes or "confidential" in source_classes:
            report(errors, path, "public-source programme may permit public sources only")
        if programme_id in programmes:
            report(errors, path, f"duplicate Programme ID '{programme_id}'")
        programmes[programme_id] = {"path": path.resolve(), "version": version, "status": status, "start": start, "end": end}

    def validate_binding(document: str, path: Path, status_label: str):
        mode = field(document, "Research governance mode").lower()
        research_date = parse_date(field(document, "Research date"))
        if not research_date:
            report(errors, path, "Research date must be a valid YYYY-MM-DD date")
        if mode == "public-source-independent":
            programme_id = field(document, "Research programme ID")
            programme_path = field(document, "Research programme record path")
            version = field(document, "Programme version / commit")
            declared_status = field(document, status_label).lower()
            reference_enterprise = field(document, "Reference enterprise")
            if status_label == "Programme status at batch creation":
                reference_enterprise = field(document, "Reference enterprise coverage")
            for label, value in {
                "Research programme ID": programme_id,
                "Research programme record path": programme_path,
                "Programme version / commit": version,
            }.items():
                if placeholder(value):
                    report(errors, path, f"public-source binding requires {label}")
            if declared_status != "active":
                report(errors, path, f"{status_label} must be active for new public-source research")
            programme_file = (ROOT / programme_path).resolve()
            try:
                programme_file.relative_to(PROGRAMME_ROOT.resolve())
            except ValueError:
                report(errors, path, "research programme record path must be inside contributions/research-programmes")
                return ("public-source-independent", programme_id, programme_path, version, reference_enterprise, research_date)
            if not programme_file.is_file():
                report(errors, path, f"referenced research programme does not exist: {programme_path}")
                return ("public-source-independent", programme_id, programme_path, version, reference_enterprise, research_date)
            programme_text = programme_file.read_text(encoding="utf-8")
            programme = programmes.get(programme_id)
            if not programme or programme["path"] != programme_file:
                report(errors, path, "programme path and ID do not resolve to the same registered programme")
            if field(programme_text, "Programme ID") != programme_id:
                report(errors, path, "referenced programme ID does not match programme record")
            if field(programme_text, "Version") not in version:
                report(errors, path, "programme version/commit does not identify the referenced programme version")
            if field(programme_text, "Status").lower() != "active":
                report(errors, path, "referenced public-source programme is not currently active")
            if not date_within_period(research_date, field(programme_text, "Effective from / until")):
                report(errors, path, "research date falls outside the public-source programme effective period")
            activity = field(document, "Research activity within approved scope")
            if not activity_is_permitted(activity, field(programme_text, "Permitted research activities")):
                report(errors, path, "research activity is not explicitly permitted by the public-source programme")
            source_class = field(document, "Research source class").lower()
            if placeholder(source_class) or "public" not in source_class:
                report(errors, path, "public-source programme requires a public research source class")
            if "restricted" in source_class or "confidential" in source_class:
                report(errors, path, "restricted/confidential evidence is prohibited under public-source-independent mode")
            if status_label == "Programme status at research start":
                if placeholder(reference_enterprise):
                    report(errors, path, "candidate dossier requires a real Reference enterprise")
                if "otchere inc" in reference_enterprise.lower():
                    report(errors, path, "OTCHERE Inc cannot be a real Reference enterprise")
                if placeholder(field(document, "External party candidate")):
                    report(errors, path, "candidate dossier requires an External party candidate")
            return ("public-source-independent", programme_id, programme_path, version, reference_enterprise, research_date)

        if mode != "enterprise-authorized":
            report(errors, path, "Research governance mode must be public-source-independent or enterprise-authorized")
            return ("invalid", "", "", "", "", research_date)

        scope_id = field(document, "Approved research scope ID")
        scope_path = field(document, "Authorization record path")
        version = field(document, "Authorization version / commit")
        status = field(document, status_label).lower()
        enterprise = field(document, "Approved enterprise subject")
        if any(placeholder(v) for v in (scope_id, scope_path, version, enterprise)):
            report(errors, path, "enterprise-authorized binding requires scope ID, authorization path, immutable version and enterprise subject")
            return ("enterprise-authorized", scope_id, scope_path, version, enterprise, research_date)
        if status != "approved":
            report(errors, path, f"{status_label} must be approved")
        scope_file = (ROOT / scope_path).resolve()
        try:
            scope_file.relative_to(SCOPE_ROOT.resolve())
        except ValueError:
            report(errors, path, "authorization record path must be inside contributions/research-scopes")
            return ("enterprise-authorized", scope_id, scope_path, version, enterprise, research_date)
        if not scope_file.is_file():
            report(errors, path, f"referenced authorization record does not exist: {scope_path}")
            return ("enterprise-authorized", scope_id, scope_path, version, enterprise, research_date)
        scope_text = scope_file.read_text(encoding="utf-8")
        scope = scopes.get(scope_id)
        if not scope or scope["path"] != scope_file:
            report(errors, path, "authorization path and scope ID do not resolve to the same registered scope")
        if field(scope_text, "Scope ID") != scope_id:
            report(errors, path, "referenced scope ID does not match scope record")
        if field(scope_text, "Decision").lower() != "approved":
            report(errors, path, "referenced scope has no approved decision")
        scope_status = field(scope_text, "Status").lower()
        transition = field(scope_text, "Status effective date")
        if not status_transition_allows(scope_status, transition, research_date):
            report(errors, path, f"research date is not permitted by current scope status '{scope_status}'")
        if field(scope_text, "Version") not in version:
            report(errors, path, "authorization version/commit does not identify the referenced scope version")
        if field(scope_text, "Enterprise legal / operating name").lower() != enterprise.lower():
            report(errors, path, "enterprise subject does not match approved scope")
        if not date_within_period(research_date, field(scope_text, "Effective from / until")):
            report(errors, path, "research date falls outside approved scope effective period")
        if not activity_is_permitted(field(document, "Research activity within approved scope"), field(scope_text, "Permitted research activities")):
            report(errors, path, "research activity is not explicitly permitted by approved enterprise scope")
        return ("enterprise-authorized", scope_id, scope_path, version, enterprise, research_date)

    manifests = {}
    for path in sorted(CANDIDATE_ROOT.glob("*/BATCH-MANIFEST.md")) if CANDIDATE_ROOT.exists() else []:
        document = path.read_text(encoding="utf-8")
        binding = validate_binding(document, path, "Programme status at batch creation" if field(document, "Research governance mode").lower() == "public-source-independent" else "Scope status at batch creation")
        manifests[path.parent.name] = binding

    if CANDIDATE_ROOT.exists():
        for inventory in sorted(CANDIDATE_ROOT.glob("*/candidate-inventory.csv")):
            with inventory.open(newline="", encoding="utf-8") as stream:
                rows = [row for row in csv.DictReader(stream) if any((value or "").strip() for value in row.values())]
            if rows and inventory.parent.name not in manifests:
                report(errors, inventory, "non-empty candidate inventory requires a BATCH-MANIFEST.md")

    dossiers = sorted(CANDIDATE_ROOT.glob("*/*/README.md")) if CANDIDATE_ROOT.exists() else []
    for path in dossiers:
        document = path.read_text(encoding="utf-8")
        public_mode = field(document, "Research governance mode").lower() == "public-source-independent"
        binding = validate_binding(document, path, "Programme status at research start" if public_mode else "Scope status at research start")
        manifest = manifests.get(path.parents[1].name)
        if not manifest:
            report(errors, path, "batch manifest is required before a candidate dossier")
        elif binding[0] != manifest[0] or binding[1:4] != manifest[1:4] or binding[5] != manifest[5]:
            report(errors, path, "batch manifest authorization, programme/scope version and research date must match dossier")
        if re.search(r"\|\s*confidential\s*\|", document, re.IGNORECASE):
            report(errors, path, "confidential evidence is prohibited in public dossiers")
        if public_mode and re.search(r"\|\s*restricted\s*\|", document, re.IGNORECASE):
            report(errors, path, "restricted evidence is prohibited under public-source-independent mode")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"OK: {len(scopes)} enterprise scope record(s), {len(programmes)} public research programme(s), {len(manifests)} batch manifest(s), {len(dossiers)} candidate dossier(s); authorization and evidence gates satisfied")
    return 0


if __name__ == "__main__":
    sys.exit(main())
