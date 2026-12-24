"""Sample emails so the dashboard runs without any API keys."""
from .models import Email

SAMPLE_EMAILS = [
    Email("demo-1", "hr@company.com", "Interview scheduled tomorrow",
          "Hello Akash, your interview is scheduled tomorrow at 11 AM. "
          "Please confirm your availability. This is urgent.", "2026-12-24"),
    Email("demo-2", "client@events.in", "Wedding shoot booking enquiry",
          "Hi RAPIDSHOOT, we need an iPhone shoot for our wedding event "
          "in Hyderabad. Please share your quotation and delivery time.", "2026-12-24"),
    Email("demo-3", "prize@lottery-win.xyz", "You are a lottery winner!",
          "Congratulations winner! Claim now your free money prize. "
          "Click here and share bank details to claim.", "2026-12-24"),
    Email("demo-4", "friend@gmail.com", "Birthday party this Sunday",
          "Hi Akash, my birthday party is this Sunday evening. "
          "Family and friends are coming. Please join us!", "2026-12-24"),
    Email("demo-5", "newsletter@techblog.com", "This week in tech",
          "Here are the top technology stories and tutorials of this week.", "2026-12-24"),
]
