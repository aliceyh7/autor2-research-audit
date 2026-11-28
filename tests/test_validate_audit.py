"""Synthetic fixtures test the gate, not research claims."""
import copy
import unittest
from scripts.validate_audit import validate


def fixtures():
    papers = []
    for i in range(8):
        papers.append({
            "identifier": f"arXiv:2401.{i:05d}", "title": "Synthetic test fixture",
            "authors": ["Test Author"], "year": 2024, "venue_or_status": "fixture",
            "source_url": "https://example.org/test", "accessed_on": "2026-11-28",
            "version": "v1", "relevance": "fixture", "core_claim": "fixture",
            "method": "fixture", "key_results": "fixture", "author_limitations": "fixture",
            "verification_status": "verified",
            "evidence": [{"supports": field, "location": "test section", "quote": "fixture"}
                         for field in ("core_claim", "method", "key_results", "author_limitations")]
        })
    checks = [{"identifier": p["identifier"], "exact_claim": "fixture",
               "source_url": p["source_url"], "location": "abstract", "quote": "fixture",
               "matches": True, "explanation": "fixture"} for p in papers[:2]]
    return papers, checks


class AuditGateTests(unittest.TestCase):
    def test_empty_draft_cannot_pass_complete_gate(self):
        self.assertEqual(validate([], []), [])
        self.assertTrue(validate([], [], complete=True))

    def test_structurally_complete_records(self):
        self.assertEqual(validate(*fixtures(), complete=True), [])

    def test_unverified_claim_missing_evidence_and_mismatch_block_progress(self):
        for change in ("unverified", "missing_quote", "mismatch", "unknown_paper"):
            papers, checks = fixtures()
            if change == "unverified":
                papers[0]["verification_status"] = "unverified"
            elif change == "missing_quote":
                papers[0]["evidence"] = []
            elif change == "mismatch":
                checks[0]["matches"] = False
            else:
                checks[0]["identifier"] = "arXiv:2501.99999"
            with self.subTest(change=change):
                self.assertTrue(validate(papers, checks, complete=True))

    def test_versions_cannot_count_as_distinct_papers(self):
        papers, checks = fixtures()
        papers[1] = copy.deepcopy(papers[0])
        papers[1]["identifier"] += "v2"
        self.assertTrue(any("duplicate" in e for e in validate(papers, checks, True)))

    def test_malformed_input_is_reported(self):
        self.assertTrue(validate({}, []))
        self.assertTrue(validate([None], [None]))


if __name__ == "__main__":
    unittest.main()
