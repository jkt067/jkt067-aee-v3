"""Tiny schema updater.

db.create_all() makes new tables but never adds columns to tables that already
exist. This adds the few columns v3 grew after launch, if they're missing.
Safe to run on every start.
"""
from sqlalchemy import inspect, text

ADD_COLUMNS = [
    ("v3_users", "help_language", "VARCHAR(32) DEFAULT 'English'"),
    ("v3_tutor_sessions", "share_token", "VARCHAR(32)"),
    ("v3_tutor_sessions", "shared_from", "INTEGER"),
    ("v3_generated_questions", "why_wrong", "JSON"),
    ("v3_generated_questions", "verified", "BOOLEAN DEFAULT FALSE"),
    ("v3_mastery", "stuck_reset_at", "TIMESTAMP WITH TIME ZONE"),
    ("v3_attempts", "choice", "VARCHAR(8)"),
    ("v3_attempts", "seconds", "INTEGER"),
    ("v3_attempts", "hints", "INTEGER"),
    ("v3_attempts", "predicted", "DOUBLE PRECISION"),
    ("v3_attempts", "p_before", "DOUBLE PRECISION"),
]


def run(db):
    insp = inspect(db.engine)
    tables = set(insp.get_table_names())
    with db.engine.begin() as conn:
        for table, column, ddl in ADD_COLUMNS:
            if table in tables and column not in {c["name"] for c in insp.get_columns(table)}:
                conn.execute(text(f"ALTER TABLE {table} ADD COLUMN {column} {ddl}"))
        if "v3_tutor_sessions" in tables:
            conn.execute(text("CREATE UNIQUE INDEX IF NOT EXISTS ix_v3_tutor_sessions_share_token "
                              "ON v3_tutor_sessions (share_token)"))
