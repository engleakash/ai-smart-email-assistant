# 📧 AI Smart Email Assistant

A beginner-friendly project. It analyzes Gmail emails with AI (Gemini), assigns a category, and prepares a reply draft in Telugu or English. **An email is never sent without your approval.**

## Architecture (How the Project Works)

```
Gmail Inbox
   │  (Gmail API + OAuth 2.0, read-only first)
   ▼
app/gmail_service.py   → fetches new emails
   ▼
app/ai_service.py      → Gemini AI analysis: category + summary + reply draft
   │                     (demo rules work if there is no API key)
   ▼
app/database.py        → saved in SQLite (data/emails.db)
   ▼
app/dashboard.py       → Streamlit dashboard: view, edit, and approve
   ▼
Gmail Draft (only after you approve, when ENABLE_DRAFTS=true)
```

Categories: **Important / Normal / Spam / Business / Personal**

## Folder Structure

```
ai-email-assistant/
├── app/
│   ├── __init__.py
│   ├── config.py          # .env settings
│   ├── models.py          # Email data shape
│   ├── database.py        # SQLite save/read
│   ├── categorizer.py     # Rule-based category (demo + fallback)
│   ├── ai_service.py      # Gemini analysis + reply generation
│   ├── gmail_service.py   # Gmail API OAuth (read-only, drafts optional)
│   ├── demo_data.py       # Sample emails (runs without keys)
│   ├── summary.py         # Daily summary
│   └── dashboard.py       # Streamlit web dashboard
├── tests/
│   └── test_categorizer.py
├── data/                  # SQLite database is created here
├── main.py                # Terminal demo run
├── requirements.txt
├── .env.example           # Copy this to create .env
├── .gitignore
└── README.md
```

## Step 1: Install the Software

1. **Python 3.10+** — install it from https://python.org. During installation, tick "Add Python to PATH".
2. **VS Code** — https://code.visualstudio.com
3. **Git** — https://git-scm.com

Check in your terminal:
```bash
python --version
git --version
```

## Step 2: Project Setup (exact commands)

```bash
cd ai-email-assistant
python -m venv venv

# Windows:
venv\Scripts\activate
# Mac / Linux:
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
```

## Step 3: Run Demo Mode (no keys needed!) ✅

First, try the demo — it works with sample emails:

```bash
python main.py
streamlit run app/dashboard.py
```

The dashboard opens in your browser (http://localhost:8501).

## Step 4: Gemini API Key (free)

1. Go to https://aistudio.google.com/apikey
2. Click "Create API key" (free)
3. Paste it into the `.env` file:
```
GEMINI_API_KEY=your_key_here
```
⚠️ Never share your key with anyone, and never upload it to GitHub. `.env` is already listed in `.gitignore`.

## Step 5: Gmail API Setup (OAuth 2.0)

1. Go to https://console.cloud.google.com and create a new project
2. "APIs & Services" → "Library" → **Gmail API** → Enable
3. "OAuth consent screen" → External → add your email as a test user
4. "Credentials" → "Create Credentials" → "OAuth client ID" → **Desktop app**
5. Download the JSON file and save it in the project folder as `credentials.json`
   (this file is also in `.gitignore` — it will not go to GitHub)
6. In `.env`:
```
DEMO_MODE=false
```

On the first run, a browser opens and asks you to log in to Google. The permission is **read-only** only (`gmail.readonly`) — the app can read your emails, but it cannot send them.

## Step 6: Enable Drafts (only after testing)

Only after the demo and read-only mode work well:
```
ENABLE_DRAFTS=true
```
Then the "Approve → Save Gmail Draft" button in the dashboard works. The draft is saved in Gmail; **to send it, you open it in Gmail and send it yourself.** The app never sends automatically.

## Safety Rules 🔒

- Never write passwords or API keys in code — use `.env` only
- Never upload `.env`, `credentials.json`, or `token.json` to GitHub
- Your approval is compulsory before any reply is sent
- No replies are generated for spam emails

## Tests

```bash
python -m pytest tests/ -v
# or without pytest:
python -m unittest discover tests
```

## Daily Summary

The "Daily Summary" section in the dashboard shows today's email count and a category-wise breakdown.

## If You See Errors

| Error | Solution |
|---|---|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again and check that the venv is activated |
| `credentials.json not found` | Follow Step 5 and place the file in the project folder, or set `DEMO_MODE=true` |
| Gemini error | Check that the key in `.env` is correct and has no extra spaces |
| Port busy | `streamlit run app/dashboard.py --server.port 8502` |
