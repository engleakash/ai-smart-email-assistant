"""Rule-based categorizer: demo mode + fallback when Gemini is unavailable."""
import re
from .models import Email

SPAM_WORDS = ["lottery", "winner", "free money", "click here", "claim now",
              "urgent transfer", "bank details", "otp share", "prize", "100% free"]
IMPORTANT_WORDS = ["urgent", "deadline", "interview", "exam", "payment due",
                   "action required", "otp", "security alert", "meeting today"]
BUSINESS_WORDS = ["invoice", "quotation", "order", "booking", "client",
                  "proposal", "payment", "delivery", "shoot", "event"]
PERSONAL_WORDS = ["birthday", "family", "amma", "nanna", "friend", "party",
                  "wedding invitation", "get together"]


def _hits(text: str, words) -> int:
    return sum(1 for w in words if w in text)


def categorize(email: Email) -> str:
    text = f"{email.subject} {email.body}".lower()
    if _hits(text, SPAM_WORDS) >= 2 or "lottery" in text:
        return "Spam"
    if _hits(text, IMPORTANT_WORDS) >= 1 and _hits(text, BUSINESS_WORDS) == 0:
        return "Important"
    if _hits(text, BUSINESS_WORDS) >= 1:
        return "Business"
    if _hits(text, PERSONAL_WORDS) >= 1:
        return "Personal"
    return "Normal"


def simple_summary(email: Email) -> str:
    body = re.sub(r"\s+", " ", email.body).strip()
    return body[:160] + ("..." if len(body) > 160 else "")
