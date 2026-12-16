# Decision Log: JobTrack

One line per decision. The AI proposes and Priyanka decides (solo project).

| # | Decision | Why | Who | Date |
|---|---|---|---|---|
| 1 | Topic: JobTrack, the student's own version of the "Notes & Todos" app | Applications carry notes and tasks act as todos; a mapping to the handout's requirements is in the brief. Professor approval not explicitly confirmed. | Priyanka | 2026-12-16 |
| 2 | Solo project; team rules adapted: still one story = one branch = one pull request | Course process stays visible in the git history | Priyanka | 2026-12-16 |
| 3 | Peer review of pull requests replaced by self-review with `bmad-code-review` | No teammate available to review | Priyanka | 2026-12-16 |
| 4 | Claude Code used as the AI coding tool (instead of GitHub Copilot) | Allowed by the course | Priyanka | 2026-12-16 |
| 5 | Schedule: Day 1 = Wed 16 Dec, Day 2 = Thu 17 Dec, Fri 18 Dec = buffer; deadline Fri 18 Dec 2026, 23:59 | Two-day timebox with a safety buffer before submission | Priyanka | 2026-12-16 |
| 6 | Tech stack: Python 3.11+, Django, SQLite, HTML/CSS/Bootstrap; Node.js 20+ for dev tools only | Fits the course (Python web app, persistent DB) and the timebox | Priyanka | 2026-12-16 |
| 7 | Scope: FR01–FR08 and NFR01–NFR06 = Must; FR09 = Bonus; FR10 = Optional | Small, finished and tested beats large and half-done | Priyanka | 2026-12-16 |
| 8 | Cut order: FR10, then FR09 polish, then UI polish; core, tests and docs never cut | Protects the graded essentials | Priyanka | 2026-12-16 |
| 9 | FR03 changed from a Done/Not Done flag on applications to job-related tasks with a Done checkbox | The old flag overlapped with application status | Priyanka | 2026-12-16 |
| 10 | FR10 limited to an in-page "Follow up?" reminder badge; email option dropped | Email needs SMTP and login details, and risks emailing real companies | Priyanka | 2026-12-16 |
| 11 | FR10 counts the 7 days from the application date | No status history is stored; adding one would be new scope | Priyanka | 2026-12-16 |
| 12 | Each task links to one application through a required dropdown (foreign key) | Shows relational modelling and avoids typos; about 30–45 minutes more than free text | Priyanka | 2026-12-16 |
| 13 | Deleting an application deletes its tasks (cascade), with a confirmation saying how many tasks go with it | No orphan tasks; the user is warned before losing data | Priyanka | 2026-12-16 |
| 14 | Editing or deleting a single task is out of scope; unticking Done is allowed | Not required by FR03; keeps the scope tight | Priyanka | 2026-12-16 |
| 15 | Application date defaults to today; future dates are rejected | Cheap and testable validation (NFR04) | Priyanka | 2026-12-16 |
| 16 | The application list is a table sorted by newest application date first | Gives "organized list" (FR02) a testable meaning | Priyanka | 2026-12-16 |
| 17 | AI analysis results are shown on screen, not saved | Saving would add a model, a migration and UI (about 1–2 hours) with no grading benefit | Priyanka | 2026-12-16 |
| 18 | If no AI key is available, FR09 is delivered as "implemented, needs key" and tested with mocked responses | NFR06: the core app must not depend on AI | Priyanka | 2026-12-16 |
| 19 | BMAD planning documents go in `docs/` (config override in `_bmad/custom/config.toml`) | The course requires deliverables in `docs/` | Priyanka | 2026-12-16 |
| 20 | Lean PRD written (`docs/prd.md`), even though the course marks it as optional | Gives testable acceptance criteria to trace from the brief through to stories and tests | Priyanka | 2026-12-16 |
| 21 | Estimates: S0 = 2 SP (value 2), FR01+FR04 = 3 (5), FR02+FR05 = 2 (5), FR03 = 5 (5), FR08 = 2 (4), FR06 = 2 (4), FR07 = 2 (4), NFR02/05 = 2 (3), FR09a = 3 (4), FR09b = 5 (4), FR10 = 2 (2); total 30 SP | Proposed by John (bmad-agent-pm), confirmed by Priyanka | Priyanka | 2026-12-16 |
| 22 | FR09 split into FR09a (page and error handling) and FR09b (AI extraction) | Couldn't be estimated as one item while the AI provider and key were uncertain; FR09a meets NFR06 on its own | Priyanka | 2026-12-16 |
| 23 | Project setup (S0) kept as its own backlog item | It gets its own branch and pull request, like every other story | Priyanka | 2026-12-16 |
| 24 | Tests and documentation are part of every story's definition of done, not separate backlog rows | Tests are written alongside each story, not squeezed in at the end | Priyanka | 2026-12-16 |
| 25 | FR09 uses the Google Gemini API (free-tier key from Google AI Studio); the key is read from `GEMINI_API_KEY` in `.env` and never committed | Free tier, so no prepaid credits needed. GitHub Copilot is a coding assistant with no API for calling from inside an app. Claude Code stays the development tool only (see row 4). | Priyanka | 2026-12-16 |
| 26 | Django 5.2 LTS (5.2.20); the venv is built with Python 3.14 (supported: 3.11–3.14) | 5.2 is supported until April 2028 and keeps the "Python 3.11+" rule. It doesn't support Python 3.15, this machine's default, and Django 6.x would need Python 3.12 or later. | Priyanka | 2026-12-16 |
| 27 | SQLite through Django models and migrations; the database file is `src/db.sqlite3`, git-ignored | FR04 requires it; no server needed; data survives a restart (NFR03) | Priyanka | 2026-12-16 |
| 28 | Layout: `manage.py`, the `config` project and one `jobs` app inside `src/`; tests in the root `tests/` package (with `__init__.py`); every command runs from the repo root; the app has no `tests.py` | Meets the course layout without path changes. Checked: `python src/manage.py test tests` finds the tests. | Priyanka | 2026-12-16 |
| 29 | One Django app, standard MTV: validation in models and forms, thin views, generic class-based views for CRUD | Boring Django keeps the timebox; no second app until there's a real reason | Priyanka | 2026-12-16 |
| 30 | Models: `Application` (status as `TextChoices`, no-future-date validator on the model field, ordering by newest date) and `Task` (`ForeignKey` with `on_delete=CASCADE`, `related_name="tasks"`); FR10 badge is a computed property | The add and edit forms share one validator; decisions 12 and 13 put into code; nothing extra stored for FR10 | Priyanka | 2026-12-16 |
| 31 | URL map in `docs/architecture.md` section 5; every write is a POST with a CSRF token, then a redirect; messages through Django's `messages` framework; the Done checkbox toggles through a POST-only URL | One pattern for all writes; a GET never changes data; consistent messages (NFR05) | Priyanka | 2026-12-16 |
| 32 | Bootstrap 5.3 (5.3.9) from the jsDelivr CDN; the only JavaScript is the Done checkbox's auto-submit | No build step; Node.js stays a dev tool only (decision 6) | Priyanka | 2026-12-16 |
| 33 | All Gemini code in `src/jobs/analyzer.py` (`is_available`, `analyze`, `AnalyzerError`); the only module that imports `google.genai`, imported inside the function | The core app loads and runs without the package or the key (NFR06) | Priyanka | 2026-12-16 |
| 34 | SDK `google-genai` 3.10.0, model `gemini-3.5-flash-lite`, JSON output with a four-list schema, 20-second timeout (`HttpOptions(timeout=20000)`, in milliseconds) | Stable and free tier, and Google recommends it for new projects; structured output avoids fragile text parsing; the timeout keeps the page responsive | Priyanka | 2026-12-16 |
| 35 | Every AI failure (API error, timeout or network error, unusable output) becomes an `AnalyzerError` with a friendly message; with no key, the analyzer page shows "AI not available" and makes no call; one attempt, no retries | FR09 AC 8 and NFR06; views never see SDK exceptions | Priyanka | 2026-12-16 |
| 36 | Tests: Django `TestCase` in `tests/`, one file per area; AI always mocked (views patch `jobs.analyzer.analyze`, service tests patch `jobs.analyzer._generate`); no test makes a network call | Tests pass without a key or internet (FR09, NFR06) | Priyanka | 2026-12-16 |
| 37 | Config: `.env` at the repo root, loaded with `python-dotenv`; `.env.example` committed; `SECRET_KEY` from the environment with a dev-only default; `DEBUG` on, local hosts only; `requirements.txt` pinned (Django 5.2.20, google-genai 3.10.0, python-dotenv 1.2.4) | Secrets never committed; reproducible install; local-only app (NFR01) | Priyanka | 2026-12-16 |
