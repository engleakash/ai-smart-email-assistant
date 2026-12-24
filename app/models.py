"""Simple data shapes for emails and AI analysis."""
from dataclasses import dataclass, field

CATEGORIES = ["Important", "Normal", "Spam", "Business", "Personal"]


@dataclass
class Email:
    id: str
    sender: str
    subject: str
    body: str
    date: str = ""


@dataclass
class Analysis:
    email_id: str
    category: str = "Normal"
    summary: str = ""
    reply_en: str = ""
    reply_te: str = ""
    approved: bool = False
    draft_id: str = ""
