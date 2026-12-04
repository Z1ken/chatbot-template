import unittest
from app.privacy import mask_pii


class TestPrivacy(unittest.TestCase):

    def test_email_masking(self):
        text = "Contact me at john@example.com"
        expected = "Contact me at [EMAIL]"
        self.assertEqual(mask_pii(text), expected)

    def test_phone_masking(self):
        text = "Call me at +77071234567"
        expected = "Call me at [PHONE]"
        self.assertEqual(mask_pii(text), expected)

    def test_email_and_phone(self):
        text = "john@example.com or +77071234567"
        expected = "[EMAIL] or [PHONE]"
        self.assertEqual(mask_pii(text), expected)

    def test_no_pii(self):
        text = "Hello, how are you?"
        self.assertEqual(mask_pii(text), text)


if __name__ == "__main__":
    unittest.main()
