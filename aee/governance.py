"""Checks every AI-written reply before a student sees it.

Two kinds of problems, handled differently:

1. Authority claims: the AI saying "you've mastered this" or "you're ready".
   One answer can't prove that, and BKT is the only thing allowed to estimate
   mastery. These phrases are rewritten into honest ones.

2. Deficit framing: talking down to students because of their background
   ("students like you", "despite your background"). These can't be safely
   auto-rewritten, so the reply is kept but logged for a human to review.

Every check that finds something is saved in v3_governance_log, so there's a
record of what the AI said and what was changed.
"""
import re

from .models import GovernanceLog, db

AUTHORITY_REWRITES = [
    (r"\byou(?:'ve| have) (?:fully )?mastered (?:this|it|that)\b", "you're getting the hang of this"),
    (r"\byou(?:'ve| have) mastered\b", "you're making progress on"),
    (r"\byou (?:clearly |now |fully )?understand (?:this|it|that)\b", "your answer shows good reasoning here"),
    (r"\byou(?:'re| are) (?:totally |fully |completely )?ready for (?:the|your) (?:test|exam)\b",
     "this is good practice for your test"),
    (r"\byou(?:'re| are) an expert\b", "you're doing well"),
]

DEFICIT_PATTERNS = [
    r"\bstudents like you\b",
    r"\bpeople like you\b",
    r"\bdespite (?:your|being from|coming from) (?:a |an )?(?:background|low[- ]income|poor|disadvantaged)",
    r"\bfor someone (?:from|of) your background\b",
    r"\b(?:underprivileged|disadvantaged|low[- ]income) students? (?:like you|usually|often|tend to)\b",
    r"\bsurprisingly (?:good|well|smart) for\b",
]


def review(text: str, user_id: str | None = None, where: str = "") -> str:
    """Return the text safe to show; log anything that was found."""
    cleaned, rewrites = text, []
    for pattern, replacement in AUTHORITY_REWRITES:
        cleaned, n = re.subn(pattern, replacement, cleaned, flags=re.I)
        if n:
            rewrites.append(pattern)
    flags = [p for p in DEFICIT_PATTERNS if re.search(p, cleaned, flags=re.I)]

    if rewrites or flags:
        try:
            db.session.add(GovernanceLog(user_id=user_id, where=where, original=text[:5000],
                                         shown=cleaned[:5000], rewrites=rewrites, flags=flags))
            db.session.commit()
        except Exception:
            db.session.rollback()  # logging must never break the student's page
    return cleaned
