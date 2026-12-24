"""Gmail API with OAuth 2.0.

Phase 1 (default): READ-ONLY scope. App can only read emails.
Phase 2: set ENABLE_DRAFTS=true in .env (after testing) to also allow
creating Gmail DRAFTS. This app NEVER sends email directly.
"""
import base64
from email.message import EmailMessage

from . import config
from .models import Email

READONLY_SCOPE = "https://www.googleapis.com/auth/gmail.readonly"
COMPOSE_SCOPE = "https://www.googleapis.com/auth/gmail.compose"  # drafts only


def _scopes():
    scopes = [READONLY_SCOPE]
    if config.ENABLE_DRAFTS:
        scopes.append(COMPOSE_SCOPE)
    return scopes


def get_service():
    """Login with OAuth. First time browser open avuthundi."""
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    creds = None
    if config.TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(config.TOKEN_FILE), _scopes())
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not config.CREDENTIALS_FILE.exists():
                raise FileNotFoundError(
                    "credentials.json not found. README Step 5 follow cheyyandi, "
                    "leda .env lo DEMO_MODE=true pettandi.")
            flow = InstalledAppFlow.from_client_secrets_file(
                str(config.CREDENTIALS_FILE), _scopes())
            creds = flow.run_local_server(port=0)
        config.TOKEN_FILE.write_text(creds.to_json())
    return build("gmail", "v1", credentials=creds)


def _body(payload) -> str:
    if payload.get("mimeType") == "text/plain" and payload["body"].get("data"):
        return base64.urlsafe_b64decode(payload["body"]["data"]).decode(
            "utf-8", errors="ignore")
    for part in payload.get("parts", []):
        text = _body(part)
        if text:
            return text
    return ""


def fetch_new_emails(service, max_results: int = 20):
    """Inbox lo latest emails teesukuntundi (read-only)."""
    result = service.users().messages().list(
        userId="me", labelIds=["INBOX"], maxResults=max_results).execute()
    emails = []
    for ref in result.get("messages", []):
        msg = service.users().messages().get(
            userId="me", id=ref["id"], format="full").execute()
        headers = {h["name"]: h["value"]
                   for h in msg["payload"].get("headers", [])}
        emails.append(Email(
            id=ref["id"], sender=headers.get("From", ""),
            subject=headers.get("Subject", "(no subject)"),
            body=_body(msg["payload"]) or msg.get("snippet", ""),
            date=headers.get("Date", "")))
    return emails


def create_draft(service, to: str, subject: str, body: str) -> str:
    """Gmail Draft create chestundi. SEND cheyyadu — meeru Gmail lo send cheyyali."""
    if not config.ENABLE_DRAFTS:
        raise PermissionError(
            "Drafts disabled. Testing tarvata .env lo ENABLE_DRAFTS=true pettandi.")
    message = EmailMessage()
    message["To"], message["Subject"] = to, f"Re: {subject}"
    message.set_content(body)
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    draft = service.users().drafts().create(
        userId="me", body={"message": {"raw": raw}}).execute()
    return draft["id"]
