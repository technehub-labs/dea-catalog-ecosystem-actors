#!/usr/bin/env python3
"""Validate candidate dossier owner-review lifecycle and disposition audit fields.

Candidate dossiers remain research artifacts. This check does not authorize
research, approve a candidate, or admit a canonical catalogue entity.
"""
from datetime import date
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CANDIDATE_ROOT = ROOT / "contributions" / "candidates"
DISPOSITIONS = {
    "accept-for-candidate-corpus",
    "return-for-evidence",
    "defer",
    "reject-out-of-scope",
    "duplicate-review",
}


def field(document: str, label: str) -> str:
    match = re.search(rf"^- {re.escape(label)}:\s*(.*?)\s*$", document, re.MULTILINE | re.IGNORECASE)
    return match.group(1).strip() if match else ""


def missing(value: str) -> bool:
    return not value or value.startswith("[") or value.lower() in {"unknown", "not recorded", "not yet decided", "none", "n/a"}


def evidence_keys(document: str) -> set[str]:
    return set(re.findall(r"^\|\s*([A-Za-z0-9][A-Za-z0-9-]*)\s*\|", document, re.MULTILINE))


def validate_dossier_text(document: str, label: str = "candidate dossier") -> list[str]:
    errors = []
    review_status = field(document, "Owner review status").lower()
    disposition = field(document, "Disposition").lower()
    if review_status not in {"pending", "completed"}:
        errors.append(f"{label}: Owner review status must be pending or completed")
        return errors

    if re.search(r"dea:ecosystem-actor-[A-Za-z0-9-]+", document):
        errors.append(f"{label}: candidate dossier must not contain a canonical EcosystemActor ID")

    public_mode = field(document, "Research governance mode").lower() == "public-source-independent"
    evidence_grade = field(document, "Evidence grade").upper()
    if public_mode and evidence_grade not in {"E0", "E1", "E2", "E3"}:
        errors.append(f"{label}: public-source dossier requires Evidence grade E0, E1, E2 or E3")

    if review_status == "pending":
        if disposition in DISPOSITIONS:
            errors.append(f"{label}: pending review cannot carry a completed disposition")
        return errors

    if disposition not in DISPOSITIONS:
        errors.append(f"{label}: completed review requires one of the five CR-EA-CAT-03 dispositions")

    if public_mode and disposition == "accept-for-candidate-corpus" and evidence_grade not in {"E2", "E3"}:
        errors.append(f"{label}: public-source candidate-corpus acceptance requires E2 or E3 evidence")
    if public_mode and evidence_grade in {"E0", "E1"} and disposition not in {"return-for-evidence", "defer", "reject-out-of-scope", "duplicate-review"}:
        errors.append(f"{label}: E0/E1 public-source evidence cannot be accepted into the candidate corpus")

    required = {
        "Reviewer": field(document, "Reviewer"),
        "Review date": field(document, "Review date"),
        "Rationale": field(document, "Rationale"),
        "Evidence reviewed": field(document, "Evidence reviewed"),
        "Decision reference": field(document, "Decision reference"),
    }
    for name, value in required.items():
        if missing(value):
            errors.append(f"{label}: completed review requires {name}")

    review_date = field(document, "Review date")
    try:
        parsed_review_date = date.fromisoformat(review_date)
        if parsed_review_date > date.today():
            errors.append(f"{label}: Review date must not be in the future")
    except ValueError:
        errors.append(f"{label}: Review date must be a valid YYYY-MM-DD date")

    decision_reference = field(document, "Decision reference")
    if not missing(decision_reference) and not (
        re.fullmatch(r"[0-9a-fA-F]{40}", decision_reference)
        or re.fullmatch(r"https://github\.com/[^/\s]+/[^/\s]+/(pull|issues)/[0-9]+", decision_reference)
    ):
        errors.append(f"{label}: Decision reference must be a full commit SHA or GitHub pull-request/issue URL")

    keys = evidence_keys(document)
    reviewed = field(document, "Evidence reviewed")
    if not missing(reviewed):
        refs = {item.strip() for item in re.split(r"[,;]", reviewed) if item.strip()}
        unknown = sorted(refs - keys)
        if unknown:
            errors.append(f"{label}: Evidence reviewed contains unknown evidence key(s): {', '.join(unknown)}")
        if not refs:
            errors.append(f"{label}: completed review must identify at least one evidence key")

    return errors


def main() -> int:
    dossiers = sorted(CANDIDATE_ROOT.glob("*/*/README.md")) if CANDIDATE_ROOT.exists() else []
    errors = []
    for path in dossiers:
        errors.extend(validate_dossier_text(path.read_text(encoding="utf-8"), str(path.relative_to(ROOT))))
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"OK: {len(dossiers)} candidate dossier(s); owner-review lifecycle and disposition audit controls satisfied")
    return 0


if __name__ == "__main__":
    sys.exit(main())
