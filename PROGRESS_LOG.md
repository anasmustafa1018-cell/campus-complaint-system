# Project Progress Record & Development Evidence

**Project:** Campus Complaint and Maintenance Management System  
**Course:** CSE-494 Software Project Management (Fall-2026)  
**Timeline:** 3 Days (Strict Deadline)

---

## Day 1 — Initiation, Planning & Core Setup
- **Planned:** Project charter, scope definition, WBS, database schema (`users`, `complaints`), and Flask project skeleton.
- **Completed:**
  - Defined 3 functional modules (Accounts, Student Complaints, Admin Management & Summary) and 2 user roles (`student`, `admin`).
  - Configured local Python virtual environment (`venv`) with `Flask>=3.0` (`requirements.txt`).
  - Created SQLite schema (`complaints.db`) with 2 tables (`users`, `complaints`) and default admin seed (`admin`).
  - Built Module 1 (Login, Registration, Logout with Werkzeug password hashing).
- **Evidence:** `app.py`, `requirements.txt`, `complaints.db`, `templates/base.html`, `templates/auth.html`.

## Day 2 — Core Feature Development & Initial Testing
- **Planned:** Student complaint submission/tracking, Admin view/status update/summary, initial unit tests.
- **Completed:**
  - Implemented Module 2 (`/student`) for submitting complaints across 5 campus categories (`Classroom`, `Laboratory`, `Furniture`, `Electricity`, `Internet`) and viewing personal complaint history.
  - Implemented Module 3 (`/admin`, `/admin/update/<cid>`) for viewing all complaints, updating statuses (`Pending`, `In Progress`, `Resolved`), and generating status/category summaries.
  - Wrote initial 4 unit tests in `test_app.py` (2 positive, 2 negative) and verified all 4 passed.
- **Evidence:** `templates/student.html`, `templates/admin.html`, `test_app.py`.

## Day 3 — Hardening, Allowed Enhancements, Verification & Closure
- **Planned:** Code audit fixes, 2 controlled enhancements, expanded test suite, database export, and Project Management Report.
- **Completed:**
  - Enabled SQLite `PRAGMA foreign_keys = ON;`, added safe `.get()` form handling, length validation, `404` handling for missing complaint IDs, and `GET`-only auto-redirect on auth routes.
  - Added 2 allowed features within Module 3: (1) Admin filtering by status/category, and (2) CSV summary export (`/admin/export`) + print-friendly summary view.
  - Upgraded UI with status badges, summary stat cards (including resolution rate %), and submission timestamps on the Admin table.
  - Expanded `test_app.py` to 11 automated tests (5 positive, 6 negative); all 11 passed (`Ran 11 tests in 7.363s — OK`).
  - Seeded sample complaints across all 5 categories and exported `database_export.sql`.
  - Completed `PROJECT_MANAGEMENT_REPORT.md` covering all 12 required SPM areas.
- **Evidence:** `app.py`, `test_app.py`, `database_export.sql`, `PROJECT_MANAGEMENT_REPORT.md`.

