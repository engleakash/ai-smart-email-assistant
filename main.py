"""Terminal demo: python main.py"""
from app import config, database
from app.ai_service import analyze
from app.demo_data import SAMPLE_EMAILS
from app.summary import summary_text


def main():
    if config.DEMO_MODE:
        emails = SAMPLE_EMAILS
        print("Demo mode (sample emails)\n")
    else:
        from app.gmail_service import get_service, fetch_new_emails
        emails = fetch_new_emails(get_service())

    for email in emails:
        analysis = analyze(email)
        database.save(email, analysis)
        print(f"[{analysis.category}] {email.subject}")
        print(f"  Summary: {analysis.summary}")
        if analysis.reply_en:
            print(f"  Reply draft ready (English + Telugu) — approval kavali\n")

    print(summary_text(database.load_all()))
    print("\nDashboard: streamlit run app/dashboard.py")


if __name__ == "__main__":
    main()
