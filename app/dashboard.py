"""Streamlit dashboard. Run: streamlit run app/dashboard.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from app import config, database
from app.ai_service import analyze
from app.demo_data import SAMPLE_EMAILS
from app.models import CATEGORIES
from app.summary import daily_summary

st.set_page_config(page_title="AI Smart Email Assistant", page_icon="📧", layout="wide")
st.title("📧 AI Smart Email Assistant")
st.caption("Approve cheste tappa email send avvadu. Replies draft matrame.")

if "loaded" not in st.session_state:
    if config.DEMO_MODE:
        emails = SAMPLE_EMAILS
        st.info("Demo mode: sample emails. Real Gmail kosam README Step 5 chudandi.")
    else:
        from app.gmail_service import get_service, fetch_new_emails
        emails = fetch_new_emails(get_service())
    for email in emails:
        database.save(email, analyze(email))
    st.session_state.loaded = True

rows = database.load_all()
summary = daily_summary(rows)

st.subheader("📊 Daily Summary")
cols = st.columns(len(CATEGORIES) + 1)
cols[0].metric("Total", summary["total"])
for col, cat in zip(cols[1:], CATEGORIES):
    col.metric(cat, summary["by_category"][cat])

selected = st.sidebar.selectbox("Category filter", ["All"] + CATEGORIES)
for row in rows:
    if selected != "All" and row["category"] != selected:
        continue
    with st.expander(f"[{row['category']}] {row['subject']} — {row['sender']}"):
        st.write("**Summary:**", row["summary"])
        st.write(row["body"])
        if row["category"] == "Spam":
            st.warning("Spam / suspicious. Reply cheyyoddu. Delete cheyyandi.")
            continue
        lang = st.radio("Reply language", ["English", "తెలుగు"], key=f"lang-{row['id']}")
        draft = st.text_area("Reply draft (edit cheyyavachu)",
                             row["reply_en"] if lang == "English" else row["reply_te"],
                             height=160, key=f"draft-{row['id']}")
        if row["approved"]:
            st.success("✅ Approved" + (f" — Gmail draft: {row['draft_id']}" if row["draft_id"] else ""))
        elif st.button("✅ Approve", key=f"approve-{row['id']}"):
            draft_id = ""
            if config.ENABLE_DRAFTS and not config.DEMO_MODE:
                from app.gmail_service import get_service, create_draft
                draft_id = create_draft(get_service(), row["sender"],
                                        row["subject"], draft)
                st.success("Gmail Draft save ayindi. Send cheyyali ante Gmail lo open cheyyandi.")
            else:
                st.success("Approved! (Demo/drafts-off: Gmail draft create cheyyaledu.)")
            database.mark_approved(row["id"], draft_id)
            st.rerun()
