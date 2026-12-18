---
title: "JobTrack Brief: Addendum"
created: 2026-12-16
updated: 2026-12-16
---

# Addendum: Detail for the PRD and Architecture

> **Scope update, 18 Dec 2026:** this planning document is kept as written on 16 Dec. Since then, FR10 (the follow-up reminder) has been cut, and the delivered scope is FR01–FR09 with NFR01–NFR06. See the [sprint change proposal](../../sprint-change-proposal.md) and [decisions.md](../../decisions.md) (42–45).

This file keeps the detail behind the brief: the requirements Priyanka supplied (recorded word for word, with typos fixed), the course rules, data decisions, technical constraints and the effort estimate.

## Functional Requirements

| ID | Requirement |
|---|---|
| FR01 | Add a new job application with company name, job title, location, application date, optional notes, and application status: Applied, Interview, Offer Received, Rejected, Withdrawn. |
| FR02 | Display all saved job applications in an organized list. |
| FR03 | **(Revised 2026-12-16)** Add and display job-related tasks and mark them as Done. Example: "Prepare CV" (Bosch), "Send follow-up email" (INNIO), "Prepare for interview" (Siemens, done), "Upload certificates" (Bosch). *Original wording, replaced because it overlapped with status: "Allow users to mark a job application as Done or Not Done (Yes or No) using a checkbox."* |
| FR04 | Store job application records persistently in an SQLite database. |
| FR05 | Automatically retrieve and display all saved applications when the application starts. |
| FR06 | Allow users to edit existing job application details. |
| FR07 | Allow users to delete an existing job application. |
| FR08 | Allow users to filter job applications by recruitment status. |
| FR09 | *AI bonus feature.* Allow users to paste a job description and use AI to extract required technical skills, qualifications, key responsibilities and important keywords. |
| FR10 | **(Revised 2026-12-16)** *Optional, if time permits.* Reminder only: highlight applications that have stayed at "Applied" for 7 or more days with a "Follow up?" reminder. *The email option was dropped: it needs an email server and login details, and risks sending real emails to companies.* |

### FR09 Acceptance Criteria

1. User can paste a job description into a text field.
2. User can start the AI analysis.
3. AI extracts required technical skills.
4. AI identifies required qualifications.
5. AI summarizes key responsibilities.
6. AI identifies important keywords.
7. Results are displayed in an organized format.
8. An error message is displayed if the AI analysis fails.

## Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR01 | Application must run locally in a web browser. |
| NFR02 | Interface must be simple and user-friendly. |
| NFR03 | Application data must remain available after restarting the application. |
| NFR04 | Required input fields must be validated. |
| NFR05 | Application must display appropriate error messages. |
| NFR06 | AI functionality must not stop the core application from working if the AI service is unavailable. |

## Course Requirements (from professor's handout, FH Kufstein)

Source: *Notes & Todos: Team Project Handout*. Its workshop timeline is ignored on the user's instruction.

- **Minimum app:** a Python web app (Django allowed) that runs locally in the browser, with input (add an entry), list entries, mark as done, persistent database storage, and saved entries shown automatically on start.
- **Bonus:** AI (an LLM) used inside the app.
- **Submission:** Fri 18 Dec 2026, 23:59, via Moodle. Either a ZIP of the project (include `.git`; leave out `.venv` and `db.sqlite3`) or a link to a public repository (or with the facilitator added as a collaborator). One person submits for the team and names all team members. No presentation.
- **Backlog method:** rate each feature's user value (1–5) and effort in story points (1, 2, 3, 5, 8, 13). Split anything above 8 or anything that can't be estimated, then rank.
- **Team rules:** the team decides and the AI proposes. Each decision goes in `docs/decisions.md` (one line: decision, why, who). One story = one branch = one pull request, reviewed by a teammate. Start a fresh chat for each task. Never commit secrets; API keys go in `.env`. Don't commit `.venv` or `db.sqlite3`.
- **Repository layout:** `.agents/skills/` (BMAD, do not edit), `docs/`, `src/` (app code), `tests/`.

### Required deliverables

| Deliverable | File | Minimum content |
|---|---|---|
| Working web app | repo root, `src/` | Runs locally; input, list, done, persistent storage, entries shown on start |
| Run instructions | `README.md`, `requirements.txt` | Create venv, install, migrate, start the server |
| Backlog | `docs/backlog.md` | Features with value, story points, rank; final status (done, partly, not done, why) |
| Architecture note | `docs/architecture.md` | Framework and storage choice with reasons, component diagram |
| Stories and task division | `docs/stories.md` | MVP stories, acceptance criteria, who owned what |
| Test evidence | `tests/`, `docs/testing.md` | Automated tests, acceptance checklist with results, known bugs |
| Retrospective | `docs/retro.md` | What worked, what did not, content of the next version |
| Decision log | `docs/decisions.md` | One line per team decision: estimates, architecture, scope |
| AI reflection | `docs/ai-reflection.md` | Each student: where AI output was accepted, changed or rejected |

Optional: a product brief and a lean PRD.

## Data Decisions (for PRD and Architecture)

- **Task → Application link:** each task belongs to exactly one application, chosen from a required dropdown (a Django `ForeignKey`). The task list shows the company from the linked application. If no applications exist yet, the task form shows "Add an application first" with a link.
- **Deleting an application deletes its tasks** (`on_delete=CASCADE`). The FR07 confirmation warns how many related tasks will also be deleted, for example "This will also delete 2 related tasks."
- **AI analysis results are not stored.** They are shown on screen only.

## Technical Constraints (for Architecture)

- Python 3.11+, Django, SQLite.
- HTML, CSS and Bootstrap for the interface.
- Node.js 20+ only for development tools.
- AI provider for FR09 is not chosen yet. The API key must be read from an environment variable and never committed to code.

## Effort Estimate (2026-12-16)

| Area | Estimate | Risk |
|---|---|---|
| Setup | ~1h | Low |
| FR01, FR02, FR04–FR08 (applications CRUD, list, filter, storage) | ~7–8h | Low |
| FR03 (tasks with Done checkbox) | ~1.5–2h | Low |
| NFR02, NFR05 (UI, error messages) | ~1.5h | Low |
| FR09 (AI analyzer) | ~3–4h | Medium–High (API key) |
| FR10 (follow-up reminder) | ~1h | Low |
| Tests, documentation, submission | ~2–3h | Medium |
| BMAD planning | ~3–4h | Low |
| **Total** | **~20–23h** | |

Cut order if behind schedule: FR10, then FR09 polish, then UI polish. Never cut core features, tests or documentation.
