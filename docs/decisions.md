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
