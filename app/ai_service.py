"""Gemini AI analysis + reply generation (Telugu & English).

No API key? Falls back to simple rules so demo mode still works.
Replies are only DRAFTS. Sending always needs user approval.
"""
import json
from . import config
from .categorizer import categorize, simple_summary
from .models import Email, Analysis, CATEGORIES

PROMPT = """You are an email assistant. Analyze this email and reply ONLY with JSON:
{{"category": one of {cats}, "summary": "1-2 lines",
  "reply_en": "professional English reply draft",
  "reply_te": "same reply in Telugu (Telugu script)"}}
If category is Spam, keep replies empty.
From: {sender}
Subject: {subject}
Body: {body}"""


def _fallback(email: Email) -> Analysis:
    category = categorize(email)
    if category == "Spam":
        return Analysis(email.id, category, "Suspicious/spam email. Reply cheyyoddu.")
    name = email.sender.split("@")[0]
    return Analysis(
        email.id, category, simple_summary(email),
        reply_en=(f"Hello {name},\n\nThank you for your email regarding "
                  f"\"{email.subject}\". I will check and get back to you shortly.\n\n"
                  "Best regards,\nAkash"),
        reply_te=(f"నమస్కారం {name} గారు,\n\n\"{email.subject}\" గురించి మీ ఇమెయిల్‌కు ధన్యవాదాలు. "
                  "నేను చూసి త్వరలో సమాధానం ఇస్తాను.\n\nధన్యవాదాలతో,\nఆకాష్"))


def analyze(email: Email) -> Analysis:
    if not config.GEMINI_API_KEY:
        return _fallback(email)
    try:
        from google import genai
        client = genai.Client(api_key=config.GEMINI_API_KEY)
        resp = client.models.generate_content(
            model=config.GEMINI_MODEL,
            contents=PROMPT.format(cats=CATEGORIES, sender=email.sender,
                                   subject=email.subject, body=email.body[:4000]))
        text = resp.text.strip().strip("`").removeprefix("json").strip()
        data = json.loads(text)
        category = data.get("category", "Normal")
        if category not in CATEGORIES:
            category = "Normal"
        return Analysis(email.id, category, data.get("summary", ""),
                        data.get("reply_en", ""), data.get("reply_te", ""))
    except Exception:
        return _fallback(email)  # AI fail ayina app crash avvadu
