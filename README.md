# 📧 AI Smart Email Assistant

Beginner-friendly project. Gmail emails ni AI (Gemini) tho analyze chesi, category cheppi, Telugu / English reply draft ready chestundi. **Meeru approve cheste tappa email eppudu send avvadu.**

## Architecture (Project ela work avuthundi)

```
Gmail Inbox
   │  (Gmail API + OAuth 2.0, read-only first)
   ▼
app/gmail_service.py   → new emails teesukuntundi
   ▼
app/ai_service.py      → Gemini AI analyze: category + summary + reply draft
   │                     (API key lekapothe demo rules work avuthayi)
   ▼
app/database.py        → SQLite lo save (data/emails.db)
   ▼
app/dashboard.py       → Streamlit dashboard: chudandi, edit cheyyandi, approve cheyyandi
   ▼
Gmail Draft (meeru approve chesina tarvata matrame, ENABLE_DRAFTS=true unte)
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
│   ├── demo_data.py       # Sample emails (keys lekunda run avuthundi)
│   ├── summary.py         # Daily summary
│   └── dashboard.py       # Streamlit web dashboard
├── tests/
│   └── test_categorizer.py
├── data/                  # SQLite database ikkada create avuthundi
├── main.py                # Terminal demo run
├── requirements.txt
├── .env.example           # Copy chesi .env cheyyandi
├── .gitignore
└── README.md
```

## Step 1: Software Install

1. **Python 3.10+** — https://python.org nundi install cheyyandi. Install chesetappudu "Add Python to PATH" tick cheyyandi.
2. **VS Code** — https://code.visualstudio.com
3. **Git** — https://git-scm.com

Check cheyyandi (terminal lo):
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

## Step 3: Demo Mode Run (keys avasaram ledu!) ✅

Munḍu demo chudandi — sample emails tho work avuthundi:

```bash
python main.py
streamlit run app/dashboard.py
```

Browser lo dashboard open avuthundi (http://localhost:8501).

## Step 4: Gemini API Key (free)

1. https://aistudio.google.com/apikey ki vellandi
2. "Create API key" click cheyyandi (free)
3. `.env` file lo paste cheyyandi:
```
GEMINI_API_KEY=mee_key_ikkada
```
⚠️ Key ni evariki share cheyyoddu, GitHub lo upload cheyyoddu. `.gitignore` lo `.env` already undi.

## Step 5: Gmail API Setup (OAuth 2.0)

1. https://console.cloud.google.com → new project create cheyyandi
2. "APIs & Services" → "Library" → **Gmail API** → Enable
3. "OAuth consent screen" → External → mee email add cheyyandi (test user)
4. "Credentials" → "Create Credentials" → "OAuth client ID" → **Desktop app**
5. JSON download chesi project folder lo `credentials.json` ani save cheyyandi
   (ee file kuda `.gitignore` lo undi — GitHub ki velladu)
6. `.env` lo:
```
DEMO_MODE=false
```

First run lo browser open ayyi Google login aduguthundi. Permission **read-only** matrame (`gmail.readonly`) — app mee emails chadavagalaru, send cheyyaleru.

## Step 6: Drafts Enable (testing tarvata matrame)

Demo + read-only bagaa work ayyaka matrame:
```
ENABLE_DRAFTS=true
```
Appudu dashboard lo "Approve → Save Gmail Draft" button work avuthundi. Draft Gmail lo save avuthundi; **send cheyyali ante meeru Gmail lo open chesi send cheyyali.** App auto-send cheyyadu.

## Safety Rules 🔒

- Passwords / API keys code lo rayoddu — `.env` matrame
- `.env`, `credentials.json`, `token.json` GitHub ki upload cheyyoddu
- Reply send cheyyadaniki mee approval compulsory
- Spam emails ki reply generate cheyyamu

## Tests

```bash
python -m pytest tests/ -v
# leda pytest lekunda:
python -m unittest discover tests
```

## Daily Summary

Dashboard lo "Daily Summary" section lo eeroju emails count, category-wise breakdown kanipistundi.

## Errors vasthe?

| Error | Solution |
|---|---|
| `ModuleNotFoundError` | `pip install -r requirements.txt` malli run cheyyandi, venv activate chesara check cheyyandi |
| `credentials.json not found` | Step 5 follow ayyi file project folder lo pettandi, leda `DEMO_MODE=true` pettandi |
| Gemini error | `.env` lo key correct ga unda, extra spaces levu kada check cheyyandi |
| Port busy | `streamlit run app/dashboard.py --server.port 8502` |
