# Student Placement Management System

An intermediate Python + SQLite project that helps a college placement cell maintain student profiles, company eligibility criteria, job applications, recruitment statuses, and placement summaries.

## Features
- Student and company registration with input validation
- Persistent SQLite database with primary keys, foreign keys, unique constraints, and CHECK constraints
- Automatic eligibility checks using CGPA and department criteria
- Student application tracking with duplicate-application prevention
- Application status updates: Applied, Shortlisted, Selected, Rejected
- Placement summaries by department
- Demo dataset loader
- Unit tests for core business rules
- Command-line menu and exception handling

## Technology
- Python 3.9+
- SQLite3 (Python standard library)
- `dataclasses`, `pathlib`, `unittest`

No third-party packages are required.

## Run
From the project folder:

```bash
python main.py
```

Choose menu option `10` to load demo records, then explore the other options. The database is created at `data/placement.db`.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Main workflow
1. Add students and companies.
2. Enter each company's minimum CGPA and eligible departments.
3. Check whether a student meets the criteria.
4. Create an application for eligible students.
5. Update the application status as recruitment progresses.
6. Review application and department-level placement summaries.

## Database design
- `students`: student profile and academic details
- `companies`: role, package, openings, and eligibility rules
- `applications`: many-to-many relationship between students and companies, with recruitment status

The `applications` table has a unique constraint on `(student_id, company_id)` to prevent duplicate applications.

## Limitations and possible extensions
This is a learning/demo application. It uses a command-line interface and simplified eligibility rules. Future improvements could include a web interface, login roles, resume uploads, interview scheduling, and configurable backlog criteria.

## Demo data
The demo records are fictional and are included only for testing. Do not treat them as real student or company records.
