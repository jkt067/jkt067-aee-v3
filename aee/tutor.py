"""Socratic tutor.

1. The student uploads a PDF or text file, or pastes text.
2. Claude pulls out 3 to 6 key concepts. These become the only skills BKT can
   track for this document. (The old app let the AI invent concept names in
   the middle of chats, which filled the database with junk "concepts".)
3. The tutor teaches by asking one question at a time. When a student answers
   one of its questions, it adds a hidden tag saying which concept was tested
   and whether the answer was right. The app strips the tag out of the reply,
   and if the concept is on the list, records the attempt for BKT.
"""
import io
import re

from werkzeug.exceptions import RequestEntityTooLarge

from flask import Blueprint, abort, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from . import bkt
from .governance import review
from .account import language_instruction
from .ai import CAREFUL
from .ai import FAST, AIUnavailable, DailyLimitReached, ask, ask_json
from .mastery import get_p_known, record_attempt
from .models import TutorMessage, TutorSession, db

bp = Blueprint("tutor", __name__, url_prefix="/tutor")

MAX_SOURCE_CHARS = 20000   # about 8 pages; keeps each AI call fast and cheap
MAX_MESSAGE_CHARS = 4000
HISTORY_TURNS = 20         # how many recent messages the tutor sees

ASSESS_TAG = re.compile(r'<assess\s+concept="([^"]+)"\s+correct="(true|false)"\s*/?>', re.I)


IMAGE_TYPES = (".jpg", ".jpeg", ".png", ".webp", ".gif")
MAX_PHOTOS = 6
TRANSCRIBE = (
    "These are photos of a student's study material (handwritten or printed notes, textbook pages, worksheets, "
    "slides or a whiteboard), in order. Transcribe all the content as clean text so it can be studied: keep "
    "headings, lists and the order. Write math in plain Unicode (x², √x, ≤, H₂O), not LaTeX. Describe diagrams "
    "in one line in brackets, like [diagram: a cell membrane with proteins]. If a word is unreadable, write [?]. "
    "Return only the transcription."
)


def shrink_photo(data: bytes) -> tuple[bytes, str]:
    """Downscale a phone photo so it uploads fast and costs fewer tokens; keeps it readable."""
    from PIL import Image, ImageOps
    img = Image.open(io.BytesIO(data))
    img = ImageOps.exif_transpose(img).convert("RGB")
    img.thumbnail((1600, 1600))
    out = io.BytesIO()
    img.save(out, "JPEG", quality=85)
    return out.getvalue(), "image/jpeg"


def photos_to_text(uploads) -> str:
    from .ai import read_images
    images = []
    for u in uploads[:MAX_PHOTOS]:
        try:
            images.append(shrink_photo(u.read()))
        except Exception:
            raise ValueError("One of the photos couldn't be opened. Try taking it again as a JPG or PNG.")
    return read_images(images, TRANSCRIBE)


def extract_text(upload) -> str:
    """Text from an uploaded .pdf, .txt or .md file."""
    name = (upload.filename or "").lower()
    data = upload.read()
    if name.endswith(".pdf"):
        from pypdf import PdfReader
        reader = PdfReader(io.BytesIO(data))
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    if name.endswith((".txt", ".md")):
        return data.decode("utf-8", errors="replace")
    raise ValueError("Please upload photos, a PDF, or a .txt or .md file.")


CONCEPT_SYSTEM = (
    "You read study material and list its key concepts. Return only a JSON object "
    '{"title": short title for the material, "concepts": [{"key": snake_case id, '
    '"name": short readable name}]} with 3 to 6 concepts that a student would need '
    "to understand. Concepts must be ideas from the material, not study skills. List them in the order "
    "they build on each other: foundational ideas first, ideas that depend on earlier ones later."
)


def find_concepts(text: str) -> tuple[str, list[dict]]:
    data = ask_json(CONCEPT_SYSTEM, text[:MAX_SOURCE_CHARS])
    concepts, seen = [], set()
    for c in data.get("concepts", [])[:6]:
        key = re.sub(r"[^a-z0-9_]", "", str(c.get("key", "")).lower().replace(" ", "_"))[:60]
        if key and key not in seen and c.get("name"):
            seen.add(key)
            concepts.append({"key": key, "name": str(c["name"])[:80]})
    if not concepts:
        raise AIUnavailable("No concepts found")
    return str(data.get("title") or "Untitled reading")[:120], concepts


def tutor_system_prompt(s: TutorSession, user=None) -> str:
    concept_list = "\n".join(f'- {c["key"]}: {c["name"]}' for c in s.concepts)
    lang = getattr(user, "help_language", None) or "English"
    first = (f"The student asked for help in {lang}: every reply you write must be in {lang}, with English "
             f"technical terms in parentheses.\n\n") if language_instruction(user) else ""
    return first + f"""You are a Socratic tutor helping a high school student understand the material below.

How to teach:
- Ask ONE clear question at a time, then wait. Keep replies short (under 120 words). End with exactly one question.
- Don't hand over answers to the material's questions. Guide with questions, and build on what the student says.
- Before saying anything is wrong, work through the student's reasoning carefully yourself. If it's right, say so, even when it's phrased differently from the notes. Never "correct" a right answer.
- Hold your ground on facts. If a confident student pushes back with a claim that's wrong, don't concede to be agreeable; check it, and if it's wrong, say so and show why in one or two lines. Concede only when they're actually right.
- Never let a wrong idea slide. If any part of the answer is wrong, even inside a mostly right answer, name that part plainly and kindly ("One thing to fix: water does cross the membrane, through ...") before moving on.
- Match your praise to the answer. Partly right gets "Part of that is right" plus what's missing. Save strong praise for answers that are fully right AND well reasoned. Vary your wording; don't open every reply with "Perfect!" or "Exactly!".
- If the student is stuck after two tries, give a hint. If still stuck, explain that one step with a short example, then ask a follow-up question to check understanding.
- Adjust to the student. If they answer everything right, skip easy checks and ask harder application or "what if" questions; probe the edge cases where careless mistakes happen. If they struggle, use simpler words and smaller steps.
- Don't re-ask something the student already answered correctly.
- Base your questions on the material. If the student asks a genuine curiosity question that goes beyond it (a deeper "why", an equation, a related topic), answer it briefly and accurately, say it goes beyond their notes, then bring them back with a question on the material. Never refuse a good question just because it isn't in the notes.
- If the student asks you to just give the answers or do their assignment, say no kindly in one sentence and give them a smaller step they can do instead.
- Write math in plain Unicode (x², √x, log₂(8), ⇌), never LaTeX. You may use **bold** for a key term; no other markdown, no headings, no tables.
- Be warm and direct. Never say "you understand" or "you've mastered" this; you can't know that from one answer.

Key ideas in this material:
{concept_list}

The material:
<material>
{s.source_text[:MAX_SOURCE_CHARS]}
</material>""" + language_instruction(user)


def parse_assessment(reply: str, allowed_keys: set[str]) -> tuple[str, tuple[str, bool] | None]:
    """Strip any assess tags from the reply; return the cleaned reply and the first valid one."""
    found = None
    for key, correct in ASSESS_TAG.findall(reply):
        if found is None and key in allowed_keys:
            found = (key, correct.lower() == "true")
    return ASSESS_TAG.sub("", reply).strip(), found


ASSESS_SYSTEM = (
    "You check one student message from a tutoring chat. Decide whether the student made a "
    "substantive claim or answer about one of the listed key ideas, and if so whether it is correct "
    "according to the material. Greetings, questions, 'I don't know', and vague statements are not "
    'answers. Return only JSON: {"concept": KEY or null, "correct": true or false}. '
    "Use only a listed KEY."
)


def assess(s: TutorSession, tutor_question: str, student_message: str) -> tuple[str, bool] | None:
    """A separate, small grading step: did this message answer something about a key idea?

    Kept apart from the chat reply on purpose. Asking the chat model to tag its own
    replies was unreliable: in real conversations it mostly forgot to.
    """
    keys = {c["key"] for c in s.concepts}
    concept_list = "\n".join(f'- {c["key"]}: {c["name"]}' for c in s.concepts)
    try:
        data = ask_json(ASSESS_SYSTEM,
                        f"Key ideas:\n{concept_list}\n\nMaterial (excerpt):\n{s.source_text[:6000]}\n\n"
                        f"Tutor's last question:\n{tutor_question}\n\nStudent's message:\n{student_message}",
                        max_tokens=100)
    except (AIUnavailable, DailyLimitReached):
        return None  # grading is a bonus; never block the conversation on it
    key = data.get("concept")
    if key in keys and isinstance(data.get("correct"), bool):
        return key, data["correct"]
    return None


def skill_id(s: TutorSession, key: str) -> str:
    return f"tutor.{s.id}.{key}"


def own_session(session_id: int) -> TutorSession:
    s = db.session.get(TutorSession, session_id)
    if s is None or s.user_id != current_user.id:
        abort(404)
    return s


@bp.route("/")
@login_required
def index():
    sessions = (TutorSession.query.filter_by(user_id=current_user.id)
                .order_by(TutorSession.created_at.desc()).all())
    return render_template("tutor/index.html", sessions=sessions)


@bp.route("/new", methods=["POST"])
@login_required
def new():
    try:
        uploads = [u for u in request.files.getlist("file") if u and u.filename]
        photos = [u for u in uploads if u.filename.lower().endswith(IMAGE_TYPES)]
        if photos:
            text = photos_to_text(photos)
        elif uploads:
            text = extract_text(uploads[0])
        else:
            text = request.form.get("text", "")
    except AIUnavailable:
        return render_template("message.html", title="Couldn't read the photos right now",
                               text="Please try again in a minute, or paste the text instead."), 503
    except ValueError as exc:
        return render_template("message.html", title="Couldn't read that file", text=str(exc)), 400
    except RequestEntityTooLarge:
        raise  # handled by the friendly "too big" page
    except Exception:
        return render_template("message.html", title="Couldn't read that file",
                               text="The file might be scanned images or damaged. Try pasting the text instead."), 400

    text = text.strip()
    if len(text) < 200:
        return render_template("message.html", title="Not enough text",
                               text="Paste or upload at least a paragraph or two of material. For photos, "
                                    "make sure the page fills the picture and the writing is in focus."), 400
    try:
        title, concepts = find_concepts(text)
    except AIUnavailable:
        return render_template("message.html", title="The tutor is unavailable",
                               text="Please try again in a minute."), 503

    s = TutorSession(user_id=current_user.id, title=title, source_text=text[:MAX_SOURCE_CHARS], concepts=concepts)
    opener = (f"Let's work through **{title}**. I'll ask questions instead of lecturing. "
              f"To start: in your own words, what do you think this material is mainly about?")
    s.messages.append(TutorMessage(role="assistant", content=opener))
    db.session.add(s)
    db.session.commit()
    return redirect(url_for("tutor.chat", session_id=s.id))


@bp.route("/<int:session_id>")
@login_required
def chat(session_id):
    s = own_session(session_id)
    progress = [{**c, "p": get_p_known(current_user.id, skill_id(s, c["key"]))} for c in s.concepts]
    prefill = ""
    focus = request.args.get("review")
    names = {c["key"]: c["name"] for c in s.concepts}
    if focus in names:
        prefill = f"Can we review {names[focus]}? Ask me a question about it."
    ask = request.args.get("ask")
    if ask:
        from . import ap
        q = ap.lookup(ask)
        if q and q.get("skill_id", "").startswith(f"tutor.{s.id}."):
            prefill = (f"I got this question wrong:\n{q['prompt']}\nCan you help me understand why the answer "
                       f"is {q['correct_answer']}? Don't just tell me, walk me through it.")
    stuck_on = request.args.get("stuck")
    if stuck_on in names:
        prefill = (f"I keep getting {names[stuck_on]} wrong. Can you show me one worked example step by step, "
                   f"then give me a similar one to try?")
    return render_template("tutor/chat.html", s=s, progress=progress, threshold=bkt.MASTERY_THRESHOLD,
                           prefill=prefill, quick=[(k, v[0]) for k, v in QUICK.items()])


@bp.route("/<int:session_id>/message", methods=["POST"])
@login_required
def message(session_id):
    s = own_session(session_id)
    text = (request.form.get("message") or "").strip()[:MAX_MESSAGE_CHARS]
    quick = QUICK.get(request.form.get("quick", ""))
    if quick:
        text = quick[1]
    if not text:
        return redirect(url_for("tutor.chat", session_id=s.id))

    history = [{"role": m.role, "content": m.content} for m in s.messages[-HISTORY_TURNS:]]
    # The API needs the conversation to start with a user turn.
    if history and history[0]["role"] != "user":
        history.insert(0, {"role": "user", "content": "(The student opened the tutoring session.)"})
    history.append({"role": "user", "content": text})

    try:
        raw = ask(tutor_system_prompt(s, current_user), history, model=CAREFUL, max_tokens=600)
    except AIUnavailable:
        return render_template("tutor/unavailable.html", s=s, text=text), 503

    reply, tagged = parse_assessment(raw, {c["key"] for c in s.concepts})
    reply = review(reply, current_user.id, "tutor")
    last_question = next((m.content for m in reversed(s.messages) if m.role == "assistant"), "")
    assessment = assess(s, last_question, text) or tagged
    s.messages.append(TutorMessage(role="user", content=text))
    s.messages.append(TutorMessage(role="assistant", content=reply or "Can you say a bit more?"))
    db.session.commit()

    if assessment:
        key, correct = assessment
        record_attempt(current_user.id, "tutor", skill_id(s, key), f"tutor{s.id}", correct)
    return redirect(url_for("tutor.chat", session_id=s.id) + "#latest")


EXPLAIN_SYSTEM = (
    "A student is explaining one key idea in their own words, to show they understand it. Compare their "
    "explanation with the study material. Return only JSON: {\"verdict\": \"solid\"|\"partial\"|\"missing\", "
    "\"got_right\": what they explained well (1-2 sentences, specific), \"gaps\": the most important thing "
    "missing or wrong, or \"\" if none (1-2 sentences), \"follow_up\": one question that pushes their "
    "understanding further}. solid = accurate and covers the core of the idea; partial = right direction "
    "with a real gap or error; missing = mostly wrong or off-topic. Speak to the student as 'you'."
)


@bp.route("/<int:session_id>/explain/<key>", methods=["GET", "POST"])
@login_required
def explain(session_id, key):
    s = own_session(session_id)
    concept = next((c for c in s.concepts if c["key"] == key), None)
    if concept is None:
        abort(404)
    if request.method == "GET":
        return render_template("tutor/explain.html", s=s, c=concept)
    text = (request.form.get("explanation") or "").strip()[:MAX_MESSAGE_CHARS]
    if len(text) < 20:
        return render_template("tutor/explain.html", s=s, c=concept, text=text,
                               error="Write at least a couple of sentences, as if teaching a friend."), 400
    try:
        data = ask_json(EXPLAIN_SYSTEM + language_instruction(current_user),
                        f"Key idea: {concept['name']}\n\nMaterial:\n{s.source_text[:12000]}\n\n"
                        f"Student's explanation:\n{text}", model=CAREFUL, max_tokens=600)
    except AIUnavailable:
        return render_template("tutor/explain.html", s=s, c=concept, text=text,
                               error="The checker is unavailable right now. Your explanation is still here; try again in a minute."), 503
    verdict = str(data.get("verdict", "")).lower()
    if verdict not in ("solid", "partial", "missing"):
        verdict = "partial"
    result = {k: review(str(data.get(k, "")), current_user.id, "explain") for k in ("got_right", "gaps", "follow_up")}
    sid = skill_id(s, key)
    before = get_p_known(current_user.id, sid)
    after = before
    if verdict != "partial":  # a partial explanation is mixed evidence; leave the estimate alone
        after = record_attempt(current_user.id, "explain", sid, f"explain{s.id}", verdict == "solid").p_known
    return render_template("tutor/explain_result.html", s=s, c=concept, text=text, verdict=verdict,
                           result=result, before=before, after=after)


# One-tap requests in the chat. Each is an ordinary tutor message (same cost as typing it).
QUICK = {
    "hint": ("Give me a hint", "Can you give me a hint for this, without giving away the answer?"),
    "example": ("Show an example", "Can you show me one worked example of this first, step by step, then let me try a similar one?"),
    "simpler": ("Explain it simpler", "I don't get it yet. Can you explain that more simply, with an everyday example?"),
    "harder": ("Quiz me harder", "I think I've got this. Ask me a harder question about it."),
    "recap": ("Recap so far", "Can you recap the key points we've covered so far in a few short lines I can keep?"),
}


@bp.route("/<int:session_id>/continue", methods=["POST"])
@login_required
def continue_in_chat(session_id):
    """Carry the follow-up question from explain-it-back into the tutor chat, so it can be answered."""
    s = own_session(session_id)
    question = (request.form.get("question") or "").strip()[:600]
    if question:
        s.messages.append(TutorMessage(role="assistant", content=question))
        db.session.commit()
    return redirect(url_for("tutor.chat", session_id=s.id) + "#latest")


@bp.route("/<int:session_id>/delete", methods=["POST"])
@login_required
def delete(session_id):
    s = own_session(session_id)
    db.session.delete(s)
    db.session.commit()
    return redirect(url_for("tutor.index"))
