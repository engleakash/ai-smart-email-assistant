import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.ai_service import analyze
from app.categorizer import categorize
from app.demo_data import SAMPLE_EMAILS
from app.models import Email
from app.summary import daily_summary


class TestCategorizer(unittest.TestCase):
    def test_demo_categories(self):
        expected = ["Important", "Business", "Spam", "Personal", "Normal"]
        self.assertEqual([categorize(e) for e in SAMPLE_EMAILS], expected)

    def test_spam_gets_no_reply(self):
        spam = Email("x", "a@b.xyz", "Lottery winner",
                     "Claim now free money prize, click here, bank details")
        result = analyze(spam)
        self.assertEqual(result.category, "Spam")
        self.assertEqual(result.reply_en, "")

    def test_reply_has_telugu_and_english(self):
        result = analyze(SAMPLE_EMAILS[1])
        self.assertTrue(result.reply_en)
        self.assertTrue(any("\u0c00" <= ch <= "\u0c7f" for ch in result.reply_te))

    def test_summary_counts(self):
        rows = [{"category": categorize(e), "subject": e.subject, "approved": 0}
                for e in SAMPLE_EMAILS]
        s = daily_summary(rows)
        self.assertEqual(s["total"], 5)
        self.assertEqual(s["by_category"]["Spam"], 1)


if __name__ == "__main__":
    unittest.main()
