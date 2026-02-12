import sqlite3
import os

DB_PATH = os.path.join("data", "jobs.db")

def get_connection():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_table():
    with get_connection() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            job_id TEXT PRIMARY KEY,
            title TEXT,
            company TEXT,
            location TEXT,
            stipend TEXT,
            duration TEXT,
            apply_by TEXT,
            responsibilities TEXT,
            skills TEXT,
            perks TEXT,
            openings INTEGER,
            url TEXT
        )
        """)


def insert_job(job: dict):
    with get_connection() as conn:
        conn.execute("""
        INSERT OR REPLACE INTO jobs VALUES (
            :job_id, :title, :company, :location, :stipend,
            :duration, :apply_by, :responsibilities,
            :skills, :perks, :openings, :url
        )
        """, job)
