import unittest
from app.human_review import requires_human_review, get_review_status


class TestHumanReview(unittest.TestCase):

    def test_loan_request(self):
        self.assertTrue(
            requires_human_review("Should this customer receive a loan?")
        )

    def test_investment_request(self):
        self.assertTrue(
            requires_human_review("Should I make this investment?")
        )

    def test_normal_request(self):
        self.assertFalse(
            requires_human_review("What are your working hours?")
        )

    def test_pending_review(self):
        self.assertEqual(
            get_review_status("Approve this credit"),
            "PENDING_REVIEW"
        )

    def test_approved(self):
        self.assertEqual(
            get_review_status("Hello, how are you?"),
            "APPROVED"
        )


if __name__ == "__main__":
    unittest.main()
