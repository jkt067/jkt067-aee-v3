"""Round 3: photos of notes, flashcards, study sheet, fading ideas, difficulty ladder, personal pace."""
import io
from datetime import date, datetime, timedelta, timezone

from aee import bkt, difficulty, pace, practice, tutor
from aee.mastery import record_attempt
from aee.models import Attempt, GeneratedQuestion, Mastery, Test, TutorSession, db
from tests.test_skeleton import app, client, sign_in  # noqa: F401


def png_bytes():
    from PIL import Image
    buf = io.BytesIO()
    Image.new("RGB", (2400, 1800), "white").save(buf, "PNG")
    return buf.getvalue()


def test_photos_of_notes_become_a_study_session(app, client, monkeypatch):
    sign_in(app, client)
    got = {}

    def fake_read(images, instruction, **k):
        got["n"], got["size"] = len(images), len(images[0][0])
        return "Cell membrane notes. " * 30
    monkeypatch.setattr("aee.ai.read_images", fake_read)
    monkeypatch.setattr(tutor, "find_concepts", lambda text: ("Cells", [{"key": "m", "name": "Membrane"}]))
    r = client.post("/tutor/new", data={"file": [(io.BytesIO(png_bytes()), "page1.png"),
                                                  (io.BytesIO(png_bytes()), "page2.jpg")]},
                    content_type="multipart/form-data")
    assert r.status_code == 302 and got["n"] == 2
    assert got["size"] < 600_000  # photos are shrunk before sending
    assert TutorSession.query.one().title == "Cells"


def test_flashcards_and_sheet_put_missed_questions_first(app, client):
    user = sign_in(app, client)
    s = TutorSession(user_id=user.id, title="Cells", source_text="x" * 50, concepts=[{"key": "o", "name": "Osmosis"}])
    db.session.add(s)
    db.session.commit()
    sid = f"tutor.{s.id}.o"
    qs = []
    for n in range(3):
        g = GeneratedQuestion(subject=f"tutor:{s.id}", skill_id=sid, prompt=f"Osmosis question number {n}?",
                              choices=["A) water moves", "B) salt moves", "C) nothing", "D) ATP"], correct_answer="A",
                              explanation="Osmosis is water diffusing.", why_wrong={"B": "Salt isn't what osmosis moves."},
                              verified=True)
        db.session.add(g)
        qs.append(g)
    db.session.add(Test(user_id=user.id, name="Bio test", date=date.today() + timedelta(days=3), tutor_session_ids=[s.id]))
    db.session.commit()
    record_attempt(user.id, "review", sid, f"gen{qs[1].id}", False, choice="B")
    t = Test.query.one()
    sheet = client.get(f"/tests/{t.id}/sheet").get_data(as_text=True)
    assert "You missed:" in sheet and "Osmosis question number 1?" in sheet and "Salt isn&#39;t what osmosis moves." in sheet
    cards = client.get(f"/cards?test={t.id}").get_data(as_text=True)
    assert "Flashcards" in cards and "Osmosis question number 1?" in cards
    assert cards.index("Osmosis question number 1?") < cards.index("Osmosis question number 0?")


def test_fading_after_a_week_without_practice(app):
    week_ago = datetime.now(timezone.utc) - timedelta(days=8)
    assert practice.is_fading(0.97, week_ago) and not practice.is_fading(0.97, datetime.now(timezone.utc))
    assert not practice.is_fading(0.5, week_ago)
    assert practice.priority(0.2, datetime.now(timezone.utc)) > practice.priority(0.97, week_ago)


def test_difficulty_ladder_picks_easier_after_a_miss(app):
    from aee.models import User
    db.session.add(User(id="x1", email="x@x.org", name="X"))
    db.session.commit()
    for i in range(12):
        db.session.add(Attempt(user_id=f"other{i}", module="ap", skill_id="s", item_id="easy", correct=True))
        db.session.add(Attempt(user_id=f"other{i}", module="ap", skill_id="s", item_id="hard", correct=i < 2))
    db.session.commit()
    difficulty._cache.clear()
    assert difficulty.is_challenge("hard") and not difficulty.is_challenge("easy")
    record_attempt("x1", "ap", "s", "q0", False)
    assert difficulty.pick(["hard", "easy"], lambda o: o, "x1", "s") == "easy"
    record_attempt("x1", "ap", "s", "q1", True)
    record_attempt("x1", "ap", "s", "q2", True)
    assert difficulty.pick(["hard", "easy"], lambda o: o, "x1", "s") == "hard"


def test_personal_pace_scales_learning(app):
    from aee.models import User
    db.session.add(User(id="slow", email="s@x.org", name="S"))
    db.session.commit()
    for k in range(3):  # three ideas, each solid only after misses first
        for r in (False, False, False, True, True, True, True, True):
            record_attempt("slow", "ap", f"ap_x.unit{k}", f"i{k}", r)
    pace._cache.clear()
    p = pace.pace("slow")
    assert p is not None and p > 1
    slower = pace.personalize(bkt.DEFAULT, p)
    assert slower.learn < bkt.DEFAULT.learn
    assert pace.burst("slow") >= 4


# ---- Found by replaying real students' records (aee/replay.py) ----

def test_never_reserves_the_question_just_answered(app, client):
    from aee import ap
    user = sign_in(app, client)
    subject = "ap_calculus_bc"
    unit = ap.skills_for(subject)[0][0]
    only = [p for p in ap.bank()[subject] if p["skill_id"] == unit]
    for p in only:
        record_attempt(user.id, "ap", unit, p["id"], False)
    page = client.get(f"/ap/{subject}?skill={unit}").get_data(as_text=True)
    item = page.split('name="item_id" value="')[1].split('"')[0]
    assert item != only[-1]["id"]
    if all(p["id"] != item for p in only):
        assert "You&#39;ve done every question" in page or "You've done every question" in page


def test_units_in_course_order():
    from aee import ap
    assert [u for u, _ in ap.skills_for("ap_calculus_bc")] == sorted(
        [u for u, _ in ap.skills_for("ap_calculus_bc")], key=lambda u: int(u.split("unit")[1]))


def test_stuck_needs_two_misses_in_a_row(app):
    from aee import coach
    from aee.models import User
    db.session.add(User(id="alt", email="a@x.org", name="A"))
    db.session.commit()
    for i, r in enumerate((False, True, False, True, False)):  # alternating: 3 misses, never 2 in a row
        record_attempt("alt", "ap", "ap_chemistry.unit2", f"q{i}", r)
    assert not coach.is_stuck("alt", "ap_chemistry.unit2")
    record_attempt("alt", "ap", "ap_chemistry.unit2", "q9", False)  # now two in a row
    assert coach.is_stuck("alt", "ap_chemistry.unit2")


def test_fast_learners_can_have_a_fast_pace(app):
    from aee.models import User
    db.session.add(User(id="fast", email="f@x.org", name="F"))
    db.session.commit()
    for k in range(3):
        for i in range(3):
            record_attempt("fast", "ap", f"ap_y.unit{k}", f"i{k}{i}", True)
    pace._cache.clear()
    assert pace.pace("fast") < 1
