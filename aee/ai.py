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
        resp = client.messages.create(model=model, max_tokens=max_tokens, system=system, messages=messages)
        return "".join(block.text for block in resp.content if block.type == "text")
    except Exception as exc:
        current_app.logger.error("Claude call failed: %s", exc)
        raise AIUnavailable(str(exc)) from exc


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
