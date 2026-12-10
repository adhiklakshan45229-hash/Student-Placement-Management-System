"""SQLite database setup and repository helpers."""
import sqlite3
from pathlib import Path

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    register_no TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    graduation_year INTEGER NOT NULL,
    cgpa REAL NOT NULL CHECK(cgpa BETWEEN 0 AND 10),
    email TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS companies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    role TEXT NOT NULL,
    minimum_cgpa REAL NOT NULL CHECK(minimum_cgpa BETWEEN 0 AND 10),
    allowed_departments TEXT NOT NULL,
    package_lpa REAL NOT NULL CHECK(package_lpa >= 0),
    openings INTEGER NOT NULL CHECK(openings > 0)
);
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    company_id INTEGER NOT NULL REFERENCES companies(id) ON DELETE CASCADE,
    status TEXT NOT NULL DEFAULT 'Applied'
        CHECK(status IN ('Applied','Shortlisted','Selected','Rejected')),
    applied_on TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(student_id, company_id)
);
"""

class Database:
    def __init__(self, db_path="placement.db"):
        self.db_path = str(db_path)

    def connect(self):
        db_folder = Path(self.db_path).parent
        db_folder.mkdir(parents=True, exist_ok=True)

        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def initialize(self):
        with self.connect() as conn:
            conn.executescript(SCHEMA)

    def execute(self, query, params=()):
        with self.connect() as conn:
            cursor = conn.execute(query, params)
            return cursor.lastrowid

    def fetch_all(self, query, params=()):
        with self.connect() as conn:
            return conn.execute(query, params).fetchall()

    def fetch_one(self, query, params=()):
        with self.connect() as conn:
            return conn.execute(query, params).fetchone()
