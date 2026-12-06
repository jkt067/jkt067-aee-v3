"""The one place the app talks to Claude.

Haiku for fast, cheap jobs (writing questions, tutoring chat); Sonnet for jobs
that need more careful reasoning (grading proofs). Every call goes through
ask(), so swapping models or adding limits later means changing one file.
"""
import json
import re

from flask import current_app

FAST = "claude-haiku-4-5"
CAREFUL = "claude-sonnet-4-6"

# Dollars per million tokens: input, output, cache write (5 min), cache read.
PRICES = {FAST: (1.00, 5.00, 1.25, 0.10), CAREFUL: (3.00, 15.00, 3.75, 0.30)}


def dollars(model, input_tokens, output_tokens, cache_write, cache_read) -> float:
    p = PRICES.get(model, PRICES[CAREFUL])
    return (input_tokens * p[0] + output_tokens * p[1] + cache_write * p[2] + cache_read * p[3]) / 1_000_000


def record_cost(model, usage):
    """Add one call's token counts to today's total. Never breaks the request."""
    from datetime import date

    from .models import AICost, db
    try:
        row = db.session.get(AICost, (date.today(), model))
        if row is None:
            row = AICost(day=date.today(), model=model, calls=0, input_tokens=0, output_tokens=0,
                         cache_write_tokens=0, cache_read_tokens=0)
            db.session.add(row)
        row.calls += 1
        row.input_tokens += getattr(usage, "input_tokens", 0) or 0
        row.output_tokens += getattr(usage, "output_tokens", 0) or 0
        row.cache_write_tokens += getattr(usage, "cache_creation_input_tokens", 0) or 0
        row.cache_read_tokens += getattr(usage, "cache_read_input_tokens", 0) or 0
        db.session.commit()
    except Exception as exc:  # cost tracking must never cost a student their answer
        db.session.rollback()
        current_app.logger.warning("Couldn't record AI cost: %s", exc)


class AIUnavailable(Exception):
    """Raised when the AI can't be reached, so pages can show a friendly message."""


class DailyLimitReached(Exception):
    """This student has used today's AI allowance."""


def count_call():
    """Count one AI call for the signed-in student; refuse past the daily limit."""
    from datetime import date

    from flask_login import current_user

    from .models import AIUsage, db
    if not current_user or not current_user.is_authenticated:
        return
    row = db.session.get(AIUsage, (current_user.id, date.today()))
    if row is None:
        row = AIUsage(user_id=current_user.id, day=date.today(), calls=0)
        db.session.add(row)
    if row.calls >= current_app.config.get("AI_DAILY_LIMIT", 300):
        raise DailyLimitReached("Daily limit reached")
    row.calls += 1
    db.session.commit()


def ask(system: str, messages: list[dict], model: str = FAST, max_tokens: int = 1000) -> str:
    count_call()
    key = current_app.config.get("ANTHROPIC_API_KEY")
    if not key:
        raise AIUnavailable("ANTHROPIC_API_KEY is not set")
    try:
        import anthropic
        client = anthropic.Anthropic(api_key=key)
        # The system prompt (instructions + the student's notes) is the same on every turn of a chat,
        # so it's cached: repeat reads cost a tenth of the normal price.
        cached_system = [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}]
        resp = client.messages.create(model=model, max_tokens=max_tokens, system=cached_system,
                                      messages=messages)
    except Exception as exc:
        current_app.logger.error("Claude call failed: %s", exc)
        raise AIUnavailable(str(exc)) from exc
    record_cost(model, getattr(resp, "usage", None))
    return "".join(block.text for block in resp.content if block.type == "text")


def read_images(images: list[tuple[bytes, str]], instruction: str, model: str = FAST, max_tokens: int = 4000) -> str:
    """Send photos (bytes, media type) with an instruction; return the text reply."""
    import base64
    content = [{"type": "image", "source": {"type": "base64", "media_type": mt,
                                            "data": base64.standard_b64encode(b).decode()}} for b, mt in images]
    content.append({"type": "text", "text": instruction})
    return ask("You transcribe photos of student study materials accurately.", [{"role": "user", "content": content}],
               model=model, max_tokens=max_tokens)


def ask_json(system: str, prompt: str, model: str = FAST, max_tokens: int = 1000) -> dict:
    """Ask for a JSON object and parse it, even if it comes wrapped in ``` fences."""
    text = ask(system, [{"role": "user", "content": prompt}], model=model, max_tokens=max_tokens)
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise AIUnavailable("The AI didn't return JSON")
    try:
        return json.loads(match.group(0))
    except json.JSONDecodeError as exc:
        raise AIUnavailable("The AI returned invalid JSON") from exc
