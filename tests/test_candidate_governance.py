import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_candidate_governance import DISPOSITIONS, validate_dossier_text


def dossier(status="completed", disposition="accept-for-candidate-corpus",
            reviewer="Owner Reviewer", review_date="2026-12-30",
            rationale="Evidence establishes a bounded exchange.",
            reviewed="E-01", decision="https://github.com/example/repo/pull/42",
            canonical=""):
    return f"""# Synthetic dossier
{canonical}
## Evidence register

| Evidence key | Claim |
|---|---|
| E-01 | Synthetic claim |
| E-02 | Another synthetic claim |

## Owner review

- Owner review status: {status}
- Reviewer: {reviewer}
- Review date: {review_date}
- Disposition: {disposition}
- Rationale: {rationale}
- Evidence reviewed: {reviewed}
- Decision reference: {decision}
"""


class CandidateGovernanceTests(unittest.TestCase):
    def test_pending_review_has_no_disposition(self):
        self.assertEqual(validate_dossier_text(dossier(status="pending", disposition="Not yet decided")), [])

    def test_each_permitted_disposition_is_accepted_when_complete(self):
        self.assertEqual(len(DISPOSITIONS), 5)
        for value in DISPOSITIONS:
            with self.subTest(disposition=value):
                self.assertEqual(validate_dossier_text(dossier(disposition=value)), [])

    def test_pending_review_cannot_have_completed_disposition(self):
        errors = validate_dossier_text(dossier(status="pending"))
        self.assertTrue(any("pending review cannot carry" in error for error in errors))

    def test_completed_review_requires_reviewer(self):
        errors = validate_dossier_text(dossier(reviewer="[reviewer]"))
        self.assertTrue(any("requires Reviewer" in error for error in errors))

    def test_completed_review_requires_valid_date(self):
        errors = validate_dossier_text(dossier(review_date="30-12-2026"))
        self.assertTrue(any("valid YYYY-MM-DD" in error for error in errors))

    def test_completed_review_requires_rationale(self):
        errors = validate_dossier_text(dossier(rationale="Not recorded"))
        self.assertTrue(any("requires Rationale" in error for error in errors))

    def test_reviewed_evidence_must_resolve(self):
        errors = validate_dossier_text(dossier(reviewed="E-99"))
        self.assertTrue(any("unknown evidence key" in error for error in errors))

    def test_completed_review_requires_decision_reference(self):
        errors = validate_dossier_text(dossier(decision="[decision reference]"))
        self.assertTrue(any("requires Decision reference" in error for error in errors))

    def test_disallowed_disposition_is_rejected(self):
        errors = validate_dossier_text(dossier(disposition="approved"))
        self.assertTrue(any("five CR-EA-CAT-03 dispositions" in error for error in errors))

    def test_canonical_identity_is_prohibited(self):
        errors = validate_dossier_text(dossier(canonical="dea:ecosystem-actor-0001"))
        self.assertTrue(any("canonical EcosystemActor ID" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
