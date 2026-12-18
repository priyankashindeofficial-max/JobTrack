---
title: "Product Brief: JobTrack"
status: final
created: 2026-12-16
updated: 2026-12-16
---

# Product Brief: JobTrack

> **Scope update, 18 Dec 2026:** this planning document is kept as written on 16 Dec. Since then, FR10 (the follow-up reminder) has been cut, and the delivered scope is FR01–FR09 with NFR01–NFR06. See the [sprint change proposal](../../sprint-change-proposal.md) and [decisions.md](../../decisions.md) (42–45).

## Executive Summary

JobTrack is a local, single-user web app for tracking job applications and the tasks tied to each one, with data stored in SQLite. As an optional bonus, it uses AI to pull skills, qualifications, responsibilities and keywords out of a pasted job description; the core app works without it.

JobTrack is a solo university course project at FH Kufstein. It is the student's own version of the course's *Notes & Todos* web app, and it must be designed, built, tested and documented using the BMAD method in **two days**: **Day 1 is Wed 16 Dec 2026 and Day 2 is Thu 17 Dec 2026**, with Fri 18 Dec kept as a buffer before the **submission deadline, Fri 18 Dec 2026, 23:59**. The scope is a deliberately small product that is finished, tested and well documented, not a large one left half done.

## The Problem

A student or graduate applying for jobs often has 10–30 applications open at once. They usually track them in a spreadsheet, in emails, or not at all. The result:

- They lose track of which companies they applied to, when, and what stage each one is at.
- Follow-ups get missed, because nothing shows that an application has gone quiet for a week.
- To-dos for each application (update the CV, upload certificates, prepare for an interview) are spread across notes and memory.
- Each job description has to be read closely by hand to work out which skills and keywords to highlight.

## The Solution

A single-user web app built with Django and opened in the browser. It provides:

- **Applications:** add, view, edit and delete job applications. Each has a company, job title, location, application date, status (Applied, Interview, Offer Received, Rejected, Withdrawn) and optional notes. Required fields are checked, with clear error messages.
- **Organized list and filter:** all applications load when the app starts, in a list the user can filter by status.
- **Tasks:** add tasks, each linked to an application chosen from a dropdown. See them in a list with the related company, and tick them off as done. Deleting an application also deletes its tasks, and the confirmation message says how many tasks will go with it.
- **AI Job Description Analyzer (bonus):** paste a job description and get the required technical skills, qualifications, key responsibilities and important keywords, shown in an organized layout. Results are shown on screen, not saved. A clear error appears if the analysis fails.
- **Follow-up reminder (optional):** applications that have stayed at "Applied" for 7 or more days are marked with a "Follow up?" reminder.

## How JobTrack Meets the Course Requirements

| Course requirement (handout) | Covered by |
|---|---|
| Python web app that runs locally in the browser | Django app (NFR01) |
| Input: add an entry | FR01 (add an application), FR03 (add a task) |
| List entries | FR02 (application list), FR03 (task list) |
| Mark as done | FR03 (task Done checkbox) |
| Store data persistently in a database | FR04 (SQLite), NFR03 |
| Show saved entries automatically on start | FR05 |
| Bonus: use AI (an LLM) in the app | FR09 (AI Job Description Analyzer) |

Applications carry free-text notes and tasks act as todos, so JobTrack is a Notes & Todos app built for one specific use: a job search.

## Who This Serves

- **Primary: an individual job seeker,** typically a student or recent graduate running several applications at once. For them, success means opening JobTrack and seeing straight away what stage every application is at and what to do next.
- **Secondary: the course professor,** who evaluates the working app, its code, its tests, its documentation and how BMAD was used. For them, success means a running app that meets the stated requirements, readable code, meaningful tests, and planning documents that can be traced from brief to stories.

## Success Criteria

The project succeeds if, by the end of Day 2:

1. **All core requirements work end to end in the browser:** FR01–FR08, meaning applications, list, tasks, storage, edit, delete and filter.
2. **The data survives a restart:** applications and tasks are still there after stopping and restarting the Django server (NFR03).
3. **Validation and errors behave correctly:** a form with a missing required field is rejected with a clear message (NFR04, NFR05).
4. **Automated tests cover the core features:** Django tests in `tests/` cover the models, form validation and the main views, and they all pass. `docs/testing.md` holds the acceptance checklist with results and any known bugs.
5. **The app still works without AI:** with no AI key configured, the app runs fully and the analyzer shows a clear "AI not available" message (NFR06).
6. **Every required course deliverable exists:** `README.md` and `requirements.txt`, plus `docs/backlog.md`, `architecture.md`, `stories.md`, `testing.md`, `retro.md`, `decisions.md` and `ai-reflection.md`.
7. **The git history shows the process:** one branch and one pull request per story. The project is submitted on Moodle by Fri 18 Dec 2026, 23:59, following the handout's submission rules (see addendum).
8. *(Bonus)* FR09 meets all 8 of its acceptance criteria when a valid API key is configured.

## Scope

**Committed (must ship):**

- FR01–FR08, with FR03 as the job-related task list.
- NFR01–NFR06.
- Tests for the core features, plus a README.

**Bonus (build on Day 2 once the core is finished):**

- FR09, the AI Job Description Analyzer, with full error handling.

**Optional (only if FR09 is finished by about 14:00 on Day 2):**

- FR10, the follow-up reminder badge.

**Explicitly out:**

- Sending emails of any kind (FR10's email option was dropped).
- User accounts, login or multiple users.
- Deployment to a public server; the app runs locally.
- Pop-up or browser notifications; the reminder is shown inside the page.
- Charts, statistics, CSV import or export, file uploads, mobile apps.
- Saving AI analysis results to the database.

**Cut order if behind schedule:** FR10, then FR09 polish, then UI polish. Core features, tests and documentation are never cut.

## Risks

| Risk | Impact | Mitigation |
|---|---|---|
| **No AI API key yet** (a Claude Pro subscription doesn't include API access). | FR09 cannot be shown working. | Decide on a provider and get a key on **Day 1**. Build FR09 so a missing key shows a clear message instead of breaking anything. If no key is available, document FR09 as "implemented, needs key" and test it with a mocked AI response. |
| Two-day timebox, about 20–23 hours of work | Unfinished features | A fixed cut order, with the core finished by the end of Day 1. |
| Testing and documentation are squeezed at the end | Lower grade | Write tests alongside each story; the BMAD documents count as part of the documentation. |
| Solo project, but the course rules assume a team (a teammate reviews each pull request, everyone writes a reflection) | Process requirements look unmet | Keep one branch and one pull request per story. Replace peer review with a self-review using `bmad-code-review`, and record this in `docs/decisions.md`. |
| The topic differs from the handout's "Notes & Todos" | The grader questions whether it fits | See the mapping table above. Record the topic choice in `docs/decisions.md`, and confirm it with the professor if possible. |

## Open Questions

1. Which AI provider will be used for FR09, and who pays for the key? It must be decided on Day 1.
