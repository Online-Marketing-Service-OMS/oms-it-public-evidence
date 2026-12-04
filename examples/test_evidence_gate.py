import unittest
from evidence_gate import Evidence, answer

class EvidenceGateTests(unittest.TestCase):
    def test_no_evidence(self):
        self.assertEqual(answer("claim", [])["status"], "unverified")
    def test_unverified(self):
        self.assertIsNone(answer("claim", [Evidence("record", False, "claim")])["claim"])
    def test_wrong_claim(self):
        self.assertEqual(answer("claim", [Evidence("record", True, "other")])["sources"], [])
    def test_supported_deduplicated(self):
        e = Evidence("record", True, "claim")
        self.assertEqual(answer("claim", [e, e]), {"status": "supported", "claim": "claim", "sources": ["record"]})
    def test_blank_source(self):
        self.assertEqual(answer("claim", [Evidence(" ", True, "claim")])["status"], "unverified")

if __name__ == "__main__":
    unittest.main()
