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


def ask(system: str, messages: list[dict], model: str = FAST, max_tokens: int = 1000) -> str:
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
