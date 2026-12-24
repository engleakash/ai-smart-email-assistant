"""Daily email summary."""
from collections import Counter
from .models import CATEGORIES


def daily_summary(rows) -> dict:
    counts = Counter(r["category"] for r in rows)
    return {
        "total": len(rows),
        "by_category": {c: counts.get(c, 0) for c in CATEGORIES},
        "needs_attention": [r["subject"] for r in rows
                            if r["category"] in ("Important", "Business")
                            and not r["approved"]],
    }


def summary_text(rows) -> str:
    s = daily_summary(rows)
    lines = [f"Eeroju total emails: {s['total']}"]
    lines += [f"- {c}: {n}" for c, n in s["by_category"].items()]
    if s["needs_attention"]:
        lines.append("Mundu chudalsinavi: " + "; ".join(s["needs_attention"]))
    return "\n".join(lines)
