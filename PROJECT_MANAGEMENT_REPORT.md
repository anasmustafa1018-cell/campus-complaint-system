# Project Management Plan & Closure Report
**Campus Complaint and Maintenance Management System**

- **Institution:** COMSATS University Islamabad, Sahiwal Campus (Department of Computer Sciences)
- **Course:** CSE-494 Software Project Management | **Credit Hours:** 3(2,1)
- **Instructor:** Mr. Bilal Shabbir Qaisar
- **Program / Semester:** BSE – 7th (Batch FA23, Section A & B)
- **Student Name:** `[Enter Your Name]` | **Reg. No.:** `CUI/[___]/SWL`

---

## 1. Project Introduction and Initiation

### 1.1 Project Introduction and Background
University campuses rely on classrooms, laboratories, furniture, electrical systems, and internet infrastructure daily. When equipment fails, students often report issues informally or via paper registers, causing delays and lost requests. This project delivers a lightweight **Campus Complaint and Maintenance Management System** built in Python (Flask) and SQLite within a strict **3-day** deadline.

### 1.2 Problem Statement
Students lack a centralized, trackable way to report campus facility issues, while administrators lack a consolidated view to update repair statuses and summarize complaint trends.

### 1.3 Project Objectives
- Provide a web-based complaint submission and tracking portal for students within 3 days.
- Provide an administrator dashboard to view complaints, update statuses (`Pending`, `In Progress`, `Resolved`), and generate a complaint summary.
- Strictly comply with all 12 mandatory project limitations (≤3 modules, 1 database, ≤2 roles, ≤5 tables, no AI/ML/external APIs, ≥3 tests including 1 negative).

### 1.4 Project Justification
A local Flask + SQLite web application requires zero cloud hosting, zero external APIs, minimal setup, and directly solves campus maintenance tracking while demonstrating core SPM principles.

### 1.5 Project Manager's Responsibilities
- Define scope, WBS, 3-day schedule, budget, and risk register.
- Enforce mandatory project limitations (preventing scope creep).
- Coordinate development, quality assurance, testing, and final demonstration.

### 1.6 Project Charter (Summary)
- **Project Title:** Campus Complaint and Maintenance Management System
- **Duration:** 3 Days (Day 1 to Day 3)
- **Budget:** PKR 15,000 (notional student/team effort + local workstation)
- **Sponsor / Client:** Course Instructor (Mr. Bilal Shabbir Qaisar) & Campus Administration
- **Success Criteria:** Working local application, 100% compliance with all 12 limitations, passing test suite (≥3 tests), SQLite DB + export, and complete SPM report.

### 1.7 Organizational Structure and Project Environment
- **Structure:** Projectized / Small Agile Team (flat structure suited for a 3-day academic sprint).
- **Environment:** Local Windows workstations using Python 3, Flask, SQLite, and offline HTML/CSS.

### 1.8 Project Team Composition and Responsibilities
| Role | Responsibility |
|------|----------------|
| Project Manager (PM) | Planning, WBS, schedule/cost/risk tracking, scope control, final report |
| Backend Developer | Flask routes (`app.py`), SQLite schema, authentication, CSV export |
| Frontend Developer | Jinja2 HTML templates, responsive offline CSS, print summary |
| QA & Test Engineer | Test plan, `unittest` suite (`test_app.py`), defect verification |

---

## 2. Project Scope Management

### 2.1 Project Scope Statement
Design, develop, test, and demonstrate a local web application enabling students to submit and track facility complaints and enabling administrators to manage complaint statuses, filter records, and export/print summaries within 3 days.

### 2.2 Functional and Non-Functional Requirements
**Functional Requirements:**
- **FR-1:** Student registration, login, and role-based logout (`student`, `admin`).
- **FR-2:** Students submit complaints with category (`Classroom`, `Laboratory`, `Furniture`, `Electricity`, `Internet`), location, and description, and view their own complaint statuses.
- **FR-3:** Admin views all complaints, updates status (`Pending`, `In Progress`, `Resolved`), views summary counts & resolution rate, filters by status/category, and exports CSV/print summary.

**Non-Functional Requirements:**
- **NFR-1 (Security):** Password hashing (`werkzeug.security`), role-based access control (`403` on unauthorized role access), SQLite foreign key enforcement.
- **NFR-2 (Portability):** Runs 100% offline with Python + Flask + SQLite.
- **NFR-3 (Usability):** Clean, responsive UI with status badges.

### 2.3 In-Scope and Out-of-Scope Features
- **In-Scope:** Account auth (2 roles), student complaint submission & tracking, admin status updates & summary, **2 allowed enhancements** (status/category filtering, CSV/print summary export).
- **Out-of-Scope:** AI/ML auto-categorization, email/SMS notifications, payment gateways, cloud deployment, mobile apps, more than 2 roles or 3 modules.

### 2.4 Work Breakdown Structure (WBS)
- **1.0 Initiation & Planning:** Charter, Scope, WBS, Schedule, Risk & Stakeholder Plans
- **2.0 Database & Backend:** SQLite Schema (`users`, `complaints`), Module 1 (Accounts), Module 2 (Student), Module 3 (Admin + Filter/Export)
- **3.0 Frontend UI:** `base.html`, `auth.html`, `student.html`, `admin.html`
- **4.0 Testing & QA:** Unit tests (`test_app.py`), Bug Fixes, DB Seed & SQL Export
- **5.0 Closure:** Screenshots, Progress Log, Final SPM Report & Demo

### 2.5 Project Deliverables
Working Flask app (`app.py`, `templates/`), SQLite database (`complaints.db`) + `database_export.sql`, automated test suite (`test_app.py`), `PROGRESS_LOG.md`, and this SPM Report (PDF).

### 2.6 Scope Validation and Scope Control
All features were validated against the 12 mandatory limitations before implementation. Any request outside the 3 modules or exceeding 2 additional features was rejected via Change Control.

### 2.7 Imposed Limitations
1. 3-day deadline | 2. Max 3 functional modules | 3. 1 database type (SQLite) | 4. Max 2 user roles | 5. Max 5 tables (2 used) | 6. No AI/ML/ChatGPT | 7. No payment/external APIs/cloud | 8. ≥3 working functionalities | 9. Self-developed & demonstrated | 10. Max 2 additional features (2 used: Filter + CSV/Print Export) | 11. Progress record maintained | 12. ≥3 test cases incl. 1 negative.

---

## 3. Project Time Management

### 3.1–3.4 Activities, Sequencing, Resources & Durations
| ID | Activity | Predecessor | Resource | Duration |
|----|----------|-------------|----------|----------|
| A1 | Initiation, Charter & Scope | — | PM | 3 hrs (Day 1) |
| A2 | DB Schema & Auth (Module 1) | A1 | Backend Dev | 4 hrs (Day 1) |
| A3 | Student Complaints (Module 2) | A2 | Backend + Frontend | 4 hrs (Day 2) |
| A4 | Admin Dashboard & Summary (Module 3) | A2 | Backend + Frontend | 5 hrs (Day 2) |
| A5 | Enhancements (Filter + CSV/Print) | A4 | Backend + Frontend | 3 hrs (Day 3) |
| A6 | Testing, Bug Fixes & DB Export | A3, A5 | QA Engineer | 3 hrs (Day 3) |
| A7 | SPM Report & Final Closure | A6 | PM + Team | 4 hrs (Day 3) |

### 3.5–3.6 3-Day Project Schedule & Gantt Chart
| Activity | Day 1 (AM) | Day 1 (PM) | Day 2 (AM) | Day 2 (PM) | Day 3 (AM) | Day 3 (PM) |
|----------|:----------:|:----------:|:----------:|:----------:|:----------:|:----------:|
| A1: Initiation & Planning | ████ | | | | | |
| A2: DB & Module 1 (Auth) | | ████ | | | | |
| A3: Module 2 (Student) | | | ████ | | | |
| A4: Module 3 (Admin) | | | | ████ | | |
| A5: Filter & CSV Export | | | | | ███ | |
| A6: Testing & DB Export | | | | | ███ | |
| A7: Report & Closure | | | | | | ████ |

### 3.7 Controlling Schedule Delays
- Daily 15-minute standups (morning & evening) to catch blockers early.
- Strict time-boxing per module and freezing new features by Day 3 noon.

---

## 4. Project Cost Management

### 4.1–4.3 Cost Estimate, Budget & Reserves
| Cost Category | Estimated Cost (PKR) | Notes |
|---------------|---------------------:|-------|
| Development Effort (4 roles × 3 days) | 12,000 | Notional student/team labor |
| Software & Tools (Python, Flask, SQLite) | 0 | Open-source / free |
| Contingency Reserve (15%) | 1,800 | Known-unknowns (bug fixes/rework) |
| **Cost Baseline** | **13,800** | |
| Management Reserve (~8.7%) | 1,200 | Unknown-unknowns |
| **Total Project Budget (BAC)** | **15,000** | |

### 4.4 Cost Control
Tracked daily against planned milestones; avoided paid tools, cloud hosting, and external APIs to keep direct monetary expenditure at PKR 0.

### 4.5 Earned Value Management (EVM) Example (End of Day 2 Check)
- **Budget at Completion (BAC):** PKR 13,800 (Cost Baseline)
- **Planned Value (PV):** PKR 9,200 (66.7% planned by end of Day 2)
- **Earned Value (EV):** PKR 9,200 (Modules 1, 2, 3 core completed on schedule)
- **Actual Cost (AC):** PKR 8,800
- **Cost Variance (CV):** `EV - AC = 9,200 - 8,800 = +400` (Under budget)
- **Schedule Variance (SV):** `EV - PV = 9,200 - 9,200 = 0` (On schedule)
- **CPI:** `EV / AC = 9,200 / 8,800 = 1.05` (Cost-efficient)
- **SPI:** `EV / PV = 9,200 / 9,200 = 1.00` (On schedule)

---

## 5. Project Quality Management

### 5.1 Quality Standards
- Clean, modular Python/Flask code, parameterized SQL queries (preventing SQL injection), password hashing, and 100% pass rate on automated tests.

### 5.2 Quality Assurance (QA) Plan
- Peer code review after each module, verifying adherence to the 12 mandatory limitations and coding standards.

### 5.3 Quality Control (QC) Plan
- Automated `unittest` execution (`.\venv\Scripts\python.exe -m unittest test_app.py -v`) and manual UI walkthrough before closure.

### 5.4 Test Cases (Summary — 11 Automated Tests Implemented)
| Test ID | Test Case | Type | Expected Result |
|---------|-----------|------|-----------------|
| TC-01 | `test_submit_complaint` | Positive | Student submits complaint; `"Complaint submitted"` flashed. |
| TC-02 | `test_admin_updates_status` | Positive | Admin updates complaint #1 to `Resolved`; resolution rate updates to `100.0%`. |
| TC-03 | `test_admin_filter_and_export_csv` | Positive | Filter returns matching category; CSV export returns HTTP 200 with header & row. |
| TC-04 | `test_wrong_password_negative` | Negative | Login with wrong password fails and flashes error message. |
| TC-05 | `test_student_cannot_open_admin_negative` | Negative | Student accessing `/admin` receives HTTP `403 Forbidden`. |
| TC-06 | `test_invalid_status_and_missing_id_negative` | Negative | Invalid status returns `400`; missing complaint ID returns `404`. |

### 5.5 Prioritization Matrix (Module/Feature Priority)
| Feature | Impact (50%) | Urgency (30%) | Compliance (20%) | Weighted Score | Priority |
|---------|:------------:|:-------------:|:----------------:|:--------------:|----------|
| Auth & Role Control | 5 | 5 | 5 | 5.0 | P1 (Must) |
| Student Complaint Submit | 5 | 5 | 5 | 5.0 | P1 (Must) |
| Admin Status & Summary | 5 | 4 | 5 | 4.7 | P1 (Must) |
| Filter & CSV Export | 4 | 3 | 5 | 3.9 | P2 (Should) |

---

## 6. Project Risk Management

### 6.1–6.5 Risk Register, Qualitative & Quantitative Analysis, Responses
| ID | Risk | Prob (1–5) | Impact (1–5) | Score | Response Strategy |
|----|------|:----------:|:------------:|:-----:|-------------------|
| R1 | Scope creep beyond 3 modules / 2 extra features | 3 | 5 | 15 (High) | **Avoid:** Enforce limitation checklist before coding. |
| R2 | Missing 3-day deadline due to UI/CSS delays | 3 | 4 | 12 (High) | **Mitigate:** Use minimal inline CSS; time-box UI work. |
| R3 | SQLite DB corruption or missing export | 2 | 5 | 10 (Med) | **Mitigate:** Maintain `database_export.sql` & `init_db()`. |
| R4 | Auth/role bypass bug (student accessing admin) | 2 | 5 | 10 (Med) | **Mitigate:** `login_required(role)` decorator + negative tests. |
| R5 | Local environment mismatch during demo | 2 | 4 | 8 (Med) | **Mitigate:** Pin `Flask>=3.0` in `requirements.txt` & use `venv`. |

**Quantitative Risk Analysis (EMV) for R2 (Schedule Slippage):**
- Probability of 0.5-day delay = `30%`; Cost of rework/overtime impact = `PKR 4,000`.
- **Expected Monetary Value (EMV)** = `0.30 × 4,000 = PKR 1,200` (covered by our PKR 1,800 contingency reserve).

### 6.6 Risk Monitoring
Risks are reviewed at each daily standup and before final test execution.

---

## 7. Project Human Resource Management

### 7.1–7.2 Team Roles & RACI Matrix
| Deliverable | PM | Backend | Frontend | QA |
|-------------|:--:|:-------:|:--------:|:--:|
| Project Charter & Schedule | **A/R** | C | C | I |
| Flask Backend & SQLite DB | A | **R** | I | C |
| HTML Templates & CSS | A | C | **R** | I |
| Unit Tests & SQL Export | A | C | I | **R** |
| Final SPM Report & Demo | **A/R** | C | C | C |

*(R = Responsible, A = Accountable, C = Consulted, I = Informed)*

### 7.3–7.5 Acquisition, Development & Conflict Handling
- **Acquisition:** Assigned from existing BSE-7th team members based on Python/HTML strengths.
- **Development:** Pair debugging on Flask/Jinja integration and shared `PROGRESS_LOG.md`.
- **Conflict Handling:** Use Collaborating/Problem-Solving first; escalate scope/design deadlocks to the PM using the 12 mandatory limitations as objective tie-breakers.

---

## 8. Project Communications Management

### 8.1–8.3 Communication Plan & Progress Reporting
| Stakeholder | Method | Frequency | Owner |
|-------------|--------|-----------|-------|
| Development Team | In-person / WhatsApp standup | Twice daily | PM |
| Course Instructor | Live Demo + PDF Report | Final Submission | PM |
| QA & Devs | `PROGRESS_LOG.md` & test runs | Per milestone | QA |

### 8.4 Sample Progress Report (End of Day 2)
- **Status:** Green (On Schedule, On Budget).
- **Completed:** SQLite DB schema, Module 1 (Auth), Module 2 (Student), Module 3 (Admin core), 4 initial tests passing.
- **Next (Day 3):** Hardening, Filter + CSV Export, expand to 11 tests, SQL export, and SPM Report.

---

## 9. Project Stakeholder Management

### 9.1–9.3 Stakeholder Register & Power/Interest Analysis
| Stakeholder | Role | Power | Interest | Quadrant / Strategy |
|-------------|------|:-----:|:--------:|---------------------|
| Mr. Bilal Shabbir Qaisar | Course Instructor | High | High | **Manage Closely** |
| University Students | End Users | Low | High | **Keep Informed** |
| Campus Admin / Maintenance | End User (Admin) | High | High | **Manage Closely** |
| Development Team | Builders | Med | High | **Keep Informed / Engage** |
| Campus IT Support | Infrastructure | Low | Low | **Monitor** |

### 9.4 Stakeholder Engagement & Monitoring
Engage instructor requirements via strict checklist verification; validate student & admin workflows via realistic test scenarios.

---

## 10. Project Procurement Management

### 10.1–10.4 Resources, Procurement Need & Plan
- **Required Resources:** Student laptops, Python 3, Flask, SQLite (bundled with Python), VS Code.
- **Is Procurement Required?** **No.** All software is open-source/free and hardware is already owned by the team, ensuring compliance with the 3-day timeline and zero external cloud/API restrictions.
- **Vendor/Selection Criteria (if applicable):** Evaluated open-source frameworks using 3 criteria: offline capability, zero-cost license, and setup speed (<30 mins) — Flask + SQLite scored highest.

---

## 11. Agile Project Management

### 11.1–11.2 Selected Approach & Rationale
- **Selected:** **Scrumban (Scrum + Kanban)** — 3-day time-boxed sprint with a visual Kanban board (`To Do → In Progress → Testing → Done`) and twice-daily standups. Best suited for a 3-day deadline with rapid feedback.

### 11.3 3-Day Sprint / Task Board
| To Do | In Progress | Testing | Done |
|-------|-------------|---------|------|
| *(Empty at closure)* | *(Empty at closure)* | *(Empty at closure)* | Charter, DB Schema, Auth, Student Portal, Admin Dashboard, Filter & CSV Export, 11 Unit Tests, SQL Export, SPM Report |

### 11.4–11.6 Agile Mindset, Managing Change & Hybrid Approach
- **Agile Mindset & Servant Leadership:** PM removes blockers (e.g., environment setup, requirement clarification) rather than micromanaging.
- **Managing Uncertainty:** Small incremental commits + automated tests catch regressions immediately.
- **Hybrid Suitability:** **Yes** — a hybrid approach (upfront Waterfall-style Charter/WBS/Limitations + Agile 3-day Scrumban execution) is ideal for academic SPM projects.

---

## 12. Project Execution, Monitoring and Closing

### 12.1–12.2 Execution & Actual vs. Planned Progress
All 7 planned activities (A1–A7) were executed over Days 1–3 and completed on schedule (SPI = 1.00).

### 12.3 Change Management & Integrated Change Control (ICC)
- **CR-01 (Approved):** Add Admin status/category filter and CSV/print summary export (within the max 2 additional features limit and Module 3).
- **CR-02 (Approved):** Fix `GET`-only auto-redirect on login/register discovered during testing.

### 12.4 Screenshots of Working Application
*(Insert screenshots of the running local app before exporting to PDF:)*
1. `[Screenshot 1: Login / Registration Page (/)]`
2. `[Screenshot 2: Student Portal (/student) — Submit & Track Complaints]`
3. `[Screenshot 3: Admin Dashboard (/admin) — Summary Cards, Filters, Status Update]`

### 12.5 Test Results
Command executed: `.\venv\Scripts\python.exe -m unittest test_app.py -v`
```text
Ran 11 tests in 7.363s — OK
```
All 11 test cases (5 positive, 6 negative) passed with 0 failures and 0 errors.

### 12.6 Final Project Closure Report
- **Scope:** 100% of core requirements + 2 allowed enhancements delivered.
- **Limitations Compliance:** 12/12 mandatory limitations verified.
- **Deliverables Handed Over:** `app.py`, `templates/`, `test_app.py`, `requirements.txt`, `complaints.db`, `database_export.sql`, `PROGRESS_LOG.md`, and this Report.

### 12.7 Lessons Learned and Future Improvements
- **Lessons Learned:** Early automated testing caught a session-redirect edge case during role switching; strict scope control prevented exceeding the 3-module and 2-extra-feature limits.
- **Future Improvements:** Add maintenance staff assignment notes, email notifications (when external services are permitted), and audit history logs.

