import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_candidate_governance import DISPOSITIONS, validate_dossier_text
from check_research_scope import activity_is_permitted, date_within_period, effective_period, status_transition_allows
from datetime import date, timedelta


def dossier(status="completed", disposition="accept-for-candidate-corpus",
            reviewer="Owner Reviewer", review_date=date.today().isoformat(),
            rationale="Evidence establishes a bounded exchange.",
            reviewed="E-01", decision="https://github.com/example/repo/pull/42",
            canonical="", public_mode=False, evidence_grade="E2"):
    mode = "- Research governance mode: public-source-independent\n" if public_mode else ""
    grade = f"- Evidence grade: {evidence_grade}\n" if public_mode and evidence_grade else ""
    return f"""# Synthetic dossier
{canonical}
{mode}{grade}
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

    def test_future_review_date_is_rejected(self):
        future = (date.today() + timedelta(days=1)).isoformat()
        errors = validate_dossier_text(dossier(review_date=future))
        self.assertTrue(any("must not be in the future" in error for error in errors))

    def test_completed_review_requires_rationale(self):
        errors = validate_dossier_text(dossier(rationale="Not recorded"))
        self.assertTrue(any("requires Rationale" in error for error in errors))

    def test_reviewed_evidence_must_resolve(self):
        errors = validate_dossier_text(dossier(reviewed="E-99"))
        self.assertTrue(any("unknown evidence key" in error for error in errors))

    def test_candidate_dossier_evidence_keys_resolve(self):
        document = dossier().replace("E-01", "C001-S01").replace("E-02", "C001-S02")
        self.assertEqual(validate_dossier_text(document), [])

    def test_unknown_candidate_dossier_evidence_key_is_rejected(self):
        document = dossier().replace("E-01", "C001-S01").replace("E-02", "C001-S02")
        document = document.replace("- Evidence reviewed: C001-S01", "- Evidence reviewed: C001-S99")
        errors = validate_dossier_text(document)
        self.assertTrue(any("unknown evidence key" in error for error in errors))

    def test_completed_review_requires_decision_reference(self):
        errors = validate_dossier_text(dossier(decision="[decision reference]"))
        self.assertTrue(any("requires Decision reference" in error for error in errors))

    def test_disallowed_disposition_is_rejected(self):
        errors = validate_dossier_text(dossier(disposition="approved"))
        self.assertTrue(any("five CR-EA-CAT-03 dispositions" in error for error in errors))

    def test_decision_reference_must_be_immutable_and_resolvable(self):
        errors = validate_dossier_text(dossier(decision="email approval"))
        self.assertTrue(any("full commit SHA or GitHub" in error for error in errors))

    def test_canonical_identity_is_prohibited(self):
        errors = validate_dossier_text(dossier(canonical="dea:ecosystem-actor-0001"))
        self.assertTrue(any("canonical EcosystemActor ID" in error for error in errors))

    def test_public_source_acceptance_requires_e2_or_e3(self):
        for grade in ("E0", "E1"):
            with self.subTest(grade=grade):
                errors = validate_dossier_text(dossier(public_mode=True, evidence_grade=grade))
                self.assertTrue(any("requires E2 or E3" in error for error in errors))

    def test_public_source_acceptance_allows_e2_and_e3(self):
        for grade in ("E2", "E3"):
            with self.subTest(grade=grade):
                self.assertEqual(validate_dossier_text(dossier(public_mode=True, evidence_grade=grade)), [])

    def test_public_source_dossier_requires_evidence_grade(self):
        errors = validate_dossier_text(dossier(public_mode=True, evidence_grade=""))
        self.assertTrue(any("requires Evidence grade" in error for error in errors))

    def test_suspended_scope_allows_only_pre_transition_historical_activity(self):
        today = date.today()
        transition = today.isoformat()
        self.assertTrue(status_transition_allows("suspended", transition, today - timedelta(days=1)))
        self.assertFalse(status_transition_allows("suspended", transition, today))
        self.assertFalse(status_transition_allows("suspended", "", today))
        self.assertFalse(status_transition_allows("suspended", "2999-12-31", today))

    def test_non_approved_scope_cannot_authorize_new_activity(self):
        today = date.today()
        for status in ("draft", "proposed", "suspended", "expired", "withdrawn"):
            with self.subTest(status=status):
                self.assertFalse(status_transition_allows(status, today.isoformat(), today))

    def test_approved_scope_status_allows_activity_subject_to_period_check(self):
        self.assertTrue(status_transition_allows("approved", "Not applicable", date.today()))

    def test_research_activity_must_match_an_explicit_permitted_activity(self):
        self.assertTrue(activity_is_permitted("public source review", "public source review; corroboration"))
        self.assertFalse(activity_is_permitted("review", "public source review; corroboration"))
        self.assertFalse(activity_is_permitted("public source review", "[specific activities]"))

    def test_scope_effective_period_rejects_expired_and_future_research_dates(self):
        today = date.today()
        start = (today - timedelta(days=30)).isoformat()
        end = (today - timedelta(days=1)).isoformat()
        period = f"{start} to {end}"
        self.assertFalse(date_within_period(today, period))
        self.assertFalse(date_within_period(today + timedelta(days=1), f"{start} to {today + timedelta(days=30)}"))
        self.assertTrue(date_within_period(today - timedelta(days=2), period))

    def test_effective_period_requires_explicit_start_and_end(self):
        self.assertEqual(effective_period("2026-01-01 to 2026-12-31"), (date(2026, 1, 1), date(2026, 12, 31)))
        self.assertEqual(effective_period("2026-01-01 until further notice"), (None, None))


if __name__ == "__main__":
    unittest.main()
