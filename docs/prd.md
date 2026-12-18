---
title: "PRD: JobTrack (lean)"
status: final
created: 2026-12-16
author: Priyanka (with John, bmad-agent-pm)
source: docs/briefs/brief-Job_Tracker-2026-12-16/brief.md, addendum.md
---

# PRD: JobTrack (lean)

## 1. Goal and scope

JobTrack is a local, single-user Django web app for tracking job applications and the tasks tied to each one. It is a solo FH Kufstein course project, due **Fri 18 Dec 2026, 23:59**. The problem, users, success criteria, risks and course mapping are in the [product brief](briefs/brief-Job_Tracker-2026-12-16/brief.md), and the original requirement wording and course rules are in the [addendum](briefs/brief-Job_Tracker-2026-12-16/addendum.md). They are not repeated here.

| Priority | Requirements |
|---|---|
| **Must** | FR01–FR08, NFR01–NFR06 |
| **Bonus** | FR09 (AI Job Description Analyzer) |
| **Optional** | FR10 (follow-up reminder badge). **Cut on 18 Dec 2026** (decision 42, [sprint change proposal](sprint-change-proposal.md)) |

**Definition of done (every story):** the acceptance criteria below pass, automated Django tests for the story are in `tests/` and passing, the story is merged through its own branch and pull request after a self-review with `bmad-code-review`, and the result is recorded in `docs/testing.md`.

## 2. Data model (requirement level)

**Application**

| Field | Rule |
|---|---|
| Company name | Required, text |
| Job title | Required, text |
| Location | Required, text |
| Application date | Required; defaults to today; future dates are rejected |
| Status | Required; one of Applied, Interview, Offer Received, Rejected, Withdrawn; defaults to Applied |
| Notes | Optional, multi-line text |

**Task**

| Field | Rule |
|---|---|
| Title | Required, text |
| Application | Required; chosen from a dropdown of existing applications. Each task belongs to exactly one application. |
| Done | Yes/No; defaults to No |

**Relationship:** an application has zero or more tasks. Deleting an application deletes all of its tasks (cascade), after a confirmation that says how many tasks will be deleted. AI analysis results (FR09) are **not** stored.

## 3. Functional requirements

**FR01: Add an application**
- Given the add form, when I submit it with all required fields valid, then the application is saved and I see it in the list with a success message.
- Given a required field is empty, when I submit, then nothing is saved and the form shows an error next to that field, with my other input kept.
- Given an application date in the future, when I submit, then nothing is saved and a date error is shown.
- The status field offers exactly the five statuses, and Applied is preselected.

**FR02: Organized list**
- Given saved applications, when I open the list, then I see a table with company, job title, location, application date and status, sorted with the newest application date first.
- Given there are no applications, when I open the list, then I see "No applications yet" and a link to add one.

**FR03: Tasks**
- Given at least one application exists, when I add a task with a title and an application chosen from the dropdown, then the task is saved and listed.
- Given no applications exist, when I open the task form, then I see "Add an application first" with a link to the add-application form, and no task can be saved.
- Given a missing title or application, when I submit, then nothing is saved and an error is shown.
- The task list shows each task's title, its linked company, and a Done checkbox.
- When I tick Done, the task is saved as done and shown as done; when I untick it, it is saved as not done.

**FR04: Persistent storage**
- Applications and tasks are stored in SQLite through Django models and migrations.
- Given saved data, when the server is stopped and restarted, then all applications and tasks are still there (see NFR03).

**FR05: Data shown on start**
- When I open the app's home URL, then the application list (FR02) loads with all saved applications, with no extra action needed.

**FR06: Edit an application**
- Given an existing application, when I open its edit form, then it is pre-filled with the current values.
- When I save valid changes, then they are stored and shown in the list with a success message.
- Invalid changes are rejected with the same validation rules as FR01, and the stored record stays unchanged.

**FR07: Delete an application**
- When I choose delete, then a confirmation page asks me to confirm before anything is deleted.
- Given the application has N tasks (N > 0), the confirmation says "This will also delete N related task(s)."
- When I confirm, then the application and all its tasks are deleted and I see a success message. When I cancel, then nothing is deleted.

**FR08: Filter by status**
- The list has a status filter with "All" plus the five statuses.
- When I choose a status, then only applications with that status are shown. When I choose "All", every application is shown.
- When no application matches the chosen status, a "No applications with this status" message is shown.

**FR09: AI Job Description Analyzer (Bonus)**. The criteria follow the addendum.
1. An analyzer page has a text field to paste a job description.
2. A button starts the analysis. Submitting an empty field shows a validation error and does not call the AI.
3. The result lists the required technical skills.
4. The result lists the required qualifications.
5. The result summarizes the key responsibilities.
6. The result lists important keywords.
7. The results are shown in four labelled sections on the same page and are not saved.
8. If the AI call fails, times out or returns unusable output, a clear error message is shown and the page stays usable.
- Tests use a mocked AI response, so they pass without a key.

**FR10: Follow-up reminder (Optional; cut on 18 Dec 2026, decision 42)**
- Given an application with status Applied and an application date 7 or more days before today, then the list shows a "Follow up?" badge on it.
- Applications with any other status, or applied fewer than 7 days ago, show no badge.
- No emails or pop-up notifications are sent.

## 4. Non-functional requirements

| ID | Requirement | How it is verified |
|---|---|---|
| NFR01 | Runs locally in a web browser | Following the README (create venv, install, migrate, runserver), the app opens at `http://127.0.0.1:8000/`. Manual check recorded in `docs/testing.md`. |
| NFR02 | Simple, user-friendly interface | Bootstrap layout with a navigation bar (Applications, Tasks, Analyzer); every page reachable within one click from the navigation bar. Manual walkthrough recorded in the acceptance checklist. |
| NFR03 | Data survives a restart | Manual test: add an application and a task, stop and restart the server, and confirm both are still listed. Recorded in `docs/testing.md`. |
| NFR04 | Required fields are validated | Automated form tests: each required field left empty produces an error, and a future application date is rejected (FR01, FR03, FR06). |
| NFR05 | Clear error messages | Automated view tests check the error and success messages. The acceptance checklist covers the empty states and the AI error. |
| NFR06 | Core app works without AI | Automated test: with no API key set, every core page returns 200, and the analyzer page shows "AI not available" instead of an error page. Manual check that the app starts with no `.env` file. |

## 5. Out of scope

- Sending emails of any kind, and pop-up or browser notifications.
- User accounts, login, or more than one user.
- Deploying to a public server.
- Editing or deleting a single task (tasks are removed only through the application cascade).
- Status history, or tracking when a status changed (FR10 counts from the application date).
- Saving AI analysis results.
- Charts, statistics, CSV import or export, file uploads, mobile apps.

## 6. AI provider (resolved 2026-12-16)

- FR09 uses the **Google Gemini API** (free-tier key from Google AI Studio). The key is read from the `GEMINI_API_KEY` environment variable (`.env`) and never committed. See decision 25 in `docs/decisions.md`. If the key stops working, FR09 is delivered as "implemented, needs key", tested with mocked responses.
