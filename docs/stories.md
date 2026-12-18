---
title: "Stories: JobTrack"
status: final
created: 2026-12-16
author: Priyanka (with John, bmad-agent-pm)
workflow: bmad-create-epics-and-stories
stepsCompleted: [1, 2, 3, 4]
inputDocuments: [docs/prd.md, docs/backlog.md, docs/architecture.md, docs/decisions.md]
---

# Stories: JobTrack

This file breaks the [backlog](backlog.md) into stories that can be built. There is one story per backlog item, in backlog rank order. Story points and priorities are unchanged from the backlog. Acceptance criteria are copied word for word from the [PRD](prd.md), and the technical notes follow the [architecture](architecture.md). Decisions are recorded in [decisions.md](decisions.md).

## Requirements coverage

| Requirement | Story | Epic |
|---|---|---|
| FR01 Add an application | FR01+FR04 | E1 |
| FR02 Organized list | FR02+FR05 | E1 |
| FR03 Tasks | FR03 | E1 |
| FR04 Persistent storage | FR01+FR04 | E1 |
| FR05 Data shown on start | FR02+FR05 | E1 |
| FR06 Edit an application | FR06 | E1 |
| FR07 Delete an application | FR07 | E1 |
| FR08 Filter by status | FR08 | E1 |
| FR09 AI Job Description Analyzer | FR09a (AC 1, 2, 8), FR09b (AC 3–7) | E2 |
| FR10 Follow-up reminder | FR10 | E3 |
| NFR01 Runs locally | S0 (README run steps) | E1 |
| NFR02 Simple interface | S0 (navigation bar), NFR02/NFR05 | E1 |
| NFR03 Data survives a restart | FR01+FR04 | E1 |
| NFR04 Required fields validated | FR01+FR04, FR03, FR06 | E1 |
| NFR05 Clear error messages | Every story's messages, checked together in NFR02/NFR05 | E1 |
| NFR06 Core app works without AI | FR09a (analyzer page shows "AI not available"); the "core pages return 200" test is in `tests/test_pages.py` | E2 |

## Epic list

### E1: Core tracker (Must, 8 stories, 20 SP)

A job seeker can record applications, see them as an organized list, filter, edit and delete them, and track tasks for each one. The data stays saved between runs. This epic works on its own and is the MVP.

### E2: AI job description analyzer (Bonus, 2 stories, 8 SP)

A job seeker can paste a job description and get its skills, qualifications, responsibilities and keywords. This builds on E1's base layout only. Without a key, the page says "AI not available" and the rest of the app keeps working.

### E3: Follow-up reminder (Optional, 1 story, 2 SP). **Cut** (decision 42)

A job seeker can see which applications have waited 7 or more days at Applied. This builds on E1's list only. It is built only if FR09 is done by about 14:00 on Day 2.

## How to read a story

- **ID** is the backlog ID. **Story points** and **Priority** are copied from [backlog.md](backlog.md) and never change.
- **Acceptance criteria** are copied word for word from [prd.md](prd.md). Where the PRD writes a criterion as a plain bullet or a numbered item, it is kept that way rather than rewritten.
- **One story = one branch = one pull request** (decision 2). Branch from `main`, merge back to `main`.
- **Definition of done (every story).** All of these must be true before the pull request is merged:
  1. Every acceptance criterion of the story passes.
  2. The story's automated Django tests are in `tests/` and pass, along with all earlier tests: `python src/manage.py test tests`.
  3. Self-review of the pull request with `bmad-code-review` (decision 3), with its findings fixed or recorded. *From Story 1.2 on: one consolidated AI review before submission (decision 44).*
  4. The result is recorded in `docs/testing.md` (tests run, manual checks, pass or fail).

---

## E1: Core tracker (Must)

### Story 1.1 · S0: Project setup

**Story points:** 2 · **Priority:** Must · **Owner:** Priyanka · **Branch:** `feature/s0-setup`

As a job seeker, I want to install JobTrack and open it in my browser by following the README, so that I can use it on my own computer without any server or account.

**Acceptance criteria** (PRD NFR01, and NFR02's navigation bar)
- NFR01: Following the README (create venv, install, migrate, runserver), the app opens at `http://127.0.0.1:8000/`. Manual check recorded in `docs/testing.md`.
- NFR02 (partly): Bootstrap layout with a navigation bar. The Applications link is added here. Tasks is added in FR03 and Analyzer in FR09a (decision 39).

**Architecture notes**
- **Files:** `src/manage.py`, `src/config/` (settings, urls, wsgi, asgi), the `src/jobs/` app with `jobs/urls.py` (`app_name = "jobs"`). Delete `jobs/tests.py`. Add `tests/__init__.py`, `requirements.txt` (Django 5.2.20, google-genai 3.10.0, python-dotenv 1.2.4), `.env.example`, a README with the run steps from architecture.md section 8, and `docs/testing.md` with an acceptance checklist section.
- **Settings:** `load_dotenv(BASE_DIR.parent / ".env")`, `GEMINI_API_KEY` from the environment (empty by default), `SECRET_KEY` with a dev default, `DEBUG = True`, local hosts only (decision 37). The app must start with no `.env` file.
- **URL / view:** `/` named `application_list`, a temporary placeholder view that renders `jobs/home.html`, which extends `base.html`. FR02+FR05 replaces it with `ApplicationListView` under the same name (decision 39).
- **Templates:** `jobs/templates/jobs/base.html` (Bootstrap 5.3.9 from jsDelivr, the navigation bar, an area that shows Django `messages`).
- **Models:** none.
- **Tests:** `tests/test_pages.py`, which checks that `/` returns 200 and shows the navigation bar.

**Definition of done:** the definition of done above, plus the NFR01 manual check (fresh venv with `py -3.14`, then install, migrate and runserver) recorded in `docs/testing.md`.

---

### Story 1.2 · FR01+FR04: Add an application, saved in SQLite

**Story points:** 3 · **Priority:** Must · **Owner:** Priyanka · **Branch:** `feature/fr01-fr04-add-application`

As a job seeker, I want to add a job application with its company, title, location, date and status, so that I have a saved record of every job I applied for.

**Acceptance criteria** (PRD FR01, FR04, NFR03, NFR04)
- FR01: Given the add form, when I submit it with all required fields valid, then the application is saved and I see it in the list with a success message. *(Tested in this story: the record is saved, the page redirects to `/`, and the success message shows. The new application appearing in the table is tested in FR02+FR05; decision 40.)*
- FR01: Given a required field is empty, when I submit, then nothing is saved and the form shows an error next to that field, with my other input kept.
- FR01: Given an application date in the future, when I submit, then nothing is saved and a date error is shown.
- FR01: The status field offers exactly the five statuses, and Applied is preselected.
- FR04: Applications and tasks are stored in SQLite through Django models and migrations. *(This story covers applications; tasks follow in FR03.)*
- FR04: Given saved data, when the server is stopped and restarted, then all applications and tasks are still there (see NFR03).
- NFR03: Manual test: add an application and a task, stop and restart the server, and confirm both are still listed. Recorded in `docs/testing.md`. *(The application part is checked here; FR03 repeats the check with a task.)*
- NFR04: Automated form tests: each required field left empty produces an error, and a future application date is rejected.

**Architecture notes**
- **URL / view:** `/applications/new/` named `application_create`, `ApplicationCreateView` (CreateView), GET and POST. On success: `messages.success`, then a redirect to `jobs:application_list`.
- **Model:** `Application` with `company_name`, `job_title`, `location` (`CharField(200)`), `application_date` (`DateField(default=date.today, validators=[no_future_date])`), `status` (`TextChoices` `Status`, default `APPLIED`), `notes` (`TextField(blank=True)`), and `Meta.ordering = ["-application_date", "-id"]`. Migration `0001`.
- **Form:** `ApplicationForm` (ModelForm) in `jobs/forms.py`. Validation lives in the model and form, not the view.
- **Template:** `jobs/application_form.html` (shared with FR06). Add an "Add application" link on the home page.
- **Tests:** `tests/test_applications.py`. Each required field left empty, a future date, five status choices with Applied preselected, a valid POST that saves, redirects and shows the message, and input kept on error.

**Definition of done:** the definition of done above, plus the NFR03 restart check for an application recorded in `docs/testing.md`.

---

### Story 1.3 · FR02+FR05: Organized list, shown on start

**Story points:** 2 · **Priority:** Must · **Owner:** Priyanka · **Branch:** `feature/fr02-fr05-application-list`

As a job seeker, I want to see all my applications in a table as soon as I open the app, newest first, so that I can see where I stand at a glance.

**Acceptance criteria** (PRD FR02, FR05, and the list part of FR01)
- FR02: Given saved applications, when I open the list, then I see a table with company, job title, location, application date and status, sorted with the newest application date first.
- FR02: Given there are no applications, when I open the list, then I see "No applications yet" and a link to add one.
- FR05: When I open the app's home URL, then the application list (FR02) loads with all saved applications, with no extra action needed.
- FR01 (list part, decision 40): after adding an application, I see it in the list with a success message.

**Architecture notes**
- **URL / view:** `/` named `application_list`. `ApplicationListView` (ListView) replaces the S0 placeholder; delete `jobs/home.html`.
- **Model:** `Application` (no change). The sort comes from `Meta.ordering`.
- **Template:** `jobs/application_list.html`, a Bootstrap table with the empty state and the add link.
- **Tests:** `tests/test_applications.py`. Columns shown, newest first (with equal dates ordered by id), the empty state text and link, `/` showing all saved applications, and a POST to add followed by the new row in the list.

**Definition of done:** the definition of done above.

---

### Story 1.4 · FR03: Tasks linked to applications

**Story points:** 5 · **Priority:** Must · **Owner:** Priyanka · **Branch:** `feature/fr03-tasks`

As a job seeker, I want to add tasks such as "send portfolio" to a specific application and tick them off, so that I know what I still have to do for each job.

**Acceptance criteria** (PRD FR03, and the task parts of FR04, NFR03 and NFR04)
- FR03: Given at least one application exists, when I add a task with a title and an application chosen from the dropdown, then the task is saved and listed.
- FR03: Given no applications exist, when I open the task form, then I see "Add an application first" with a link to the add-application form, and no task can be saved.
- FR03: Given a missing title or application, when I submit, then nothing is saved and an error is shown.
- FR03: The task list shows each task's title, its linked company, and a Done checkbox.
- FR03: When I tick Done, the task is saved as done and shown as done; when I untick it, it is saved as not done.
- FR04 / NFR03: Applications and tasks are stored in SQLite and are still there after the server is stopped and restarted (manual check recorded in `docs/testing.md`).
- NFR04: Each required task field left empty produces an error.

**Architecture notes**
- **URLs / views:**
  - `/tasks/` named `task_list`: `TaskListView` (ListView, `select_related("application")`).
  - `/tasks/new/` named `task_create`: `TaskCreateView` (CreateView). With no applications, it shows "Add an application first" with a link to `jobs:application_create` and does not render the form. A POST then saves nothing.
  - `/tasks/<int:pk>/toggle/` named `task_toggle`: a `task_toggle` function, **POST only**. It sets `done` from the checkbox and redirects to `task_list`. A GET changes nothing. An unknown `pk` returns 404.
- **Model:** `Task` with `title` (`CharField(200)`), `application` (`ForeignKey(Application, on_delete=CASCADE, related_name="tasks")`), `done` (`BooleanField(default=False)`), and `Meta.ordering = ["done", "-id"]`. Migration `0002`.
- **Form:** `TaskForm` (ModelForm) with the application dropdown.
- **Templates:** `jobs/task_list.html` (the Done checkbox sits in a small form with `onchange="this.form.submit()"`, the app's only JavaScript) and `jobs/task_form.html`. Add the **Tasks** link to the navigation bar in `base.html`.
- **Tests:** `tests/test_tasks.py`. A valid add, the no-applications message with no save, a missing title, a missing application, the list showing the company, tick and untick through POST, a GET to toggle changing nothing, and 404 for an unknown task.

**Definition of done:** the definition of done above, plus the NFR03 restart check with an application and a task recorded in `docs/testing.md`.

---

### Story 1.5 · FR08: Filter by status

**Story points:** 2 · **Priority:** Must · **Owner:** Priyanka · **Branch:** `feature/fr08-status-filter`

As a job seeker, I want to filter my applications by status, so that I can focus on, for example, the ones where I have an interview.

**Acceptance criteria** (PRD FR08)
- The list has a status filter with "All" plus the five statuses.
- When I choose a status, then only applications with that status are shown. When I choose "All", every application is shown.
- When no application matches the chosen status, a "No applications with this status" message is shown.

**Architecture notes**
- **URL / view:** `/` named `application_list`. `ApplicationListView` reads `?status=<value>`. A missing or unknown value means All.
- **Model:** none changed. The filter uses `Application.Status` values.
- **Template:** `jobs/application_list.html` gets a GET form with the status dropdown. The "No applications with this status" message is separate from FR02's "No applications yet".
- **Tests:** `tests/test_applications.py`. Each status filters correctly, All shows everything, an unknown value shows everything, and the no-match message appears.

**Definition of done:** the definition of done above.

---

### Story 1.6 · FR06: Edit an application

**Story points:** 2 · **Priority:** Must · **Owner:** Priyanka · **Branch:** `feature/fr06-edit-application`

As a job seeker, I want to edit an application, for example to change its status to Interview, so that my records stay up to date.

**Acceptance criteria** (PRD FR06, NFR04)
- Given an existing application, when I open its edit form, then it is pre-filled with the current values.
- When I save valid changes, then they are stored and shown in the list with a success message.
- Invalid changes are rejected with the same validation rules as FR01, and the stored record stays unchanged.

**Architecture notes**
- **URL / view:** `/applications/<int:pk>/edit/` named `application_update`, `ApplicationUpdateView` (UpdateView), GET and POST. Success: `messages.success`, then a redirect to the list. An unknown `pk` returns 404.
- **Model / form:** reuse `ApplicationForm` and the model's `no_future_date` validator, so the rules are the same as FR01.
- **Template:** reuse `jobs/application_form.html`. Add an Edit link to each row of `application_list.html`.
- **Tests:** `tests/test_applications.py`. Pre-filled values, a valid save with the message and the change shown in the list, an empty required field and a future date rejected with the database record unchanged, and 404 for an unknown id.

**Definition of done:** the definition of done above.

---

### Story 1.7 · FR07: Delete an application, with a task-count warning

**Story points:** 2 · **Priority:** Must · **Owner:** Priyanka · **Branch:** `feature/fr07-delete-application`

As a job seeker, I want to delete an application I no longer need, with a warning about its tasks, so that my list stays clean and I don't lose tasks by accident.

**Acceptance criteria** (PRD FR07)
- When I choose delete, then a confirmation page asks me to confirm before anything is deleted.
- Given the application has N tasks (N > 0), the confirmation says "This will also delete N related task(s)."
- When I confirm, then the application and all its tasks are deleted and I see a success message. When I cancel, then nothing is deleted.

**Architecture notes**
- **URL / view:** `/applications/<int:pk>/delete/` named `application_delete`, `ApplicationDeleteView` (DeleteView). GET shows the confirmation with `task_count` and changes nothing. POST deletes (cascade), sets `messages.success` and redirects to the list. Cancel is a link back to the list, so it never sends a POST. An unknown `pk` returns 404.
- **Model:** none changed. The cascade comes from `Task.application` `on_delete=CASCADE` (decision 13).
- **Template:** `jobs/application_confirm_delete.html`. Add a Delete link to each row of `application_list.html`.
- **Tests:** `tests/test_applications.py`. A GET deletes nothing, the warning text for N = 2, no warning for N = 0, a POST deletes the application and its tasks (task count goes to 0) and shows the message, and 404 for an unknown id.

**Definition of done:** the definition of done above.

---

### Story 1.8 · NFR02/NFR05: UI polish, messages and empty states

**Story points:** 2 · **Priority:** Must · **Owner:** Priyanka · **Branch:** `feature/nfr02-nfr05-ui-polish`

As a job seeker, I want every page to look consistent and tell me clearly what happened, so that the app is easy to use without instructions.

**Acceptance criteria** (PRD NFR02, NFR05)
- NFR02: Bootstrap layout with a navigation bar (Applications, Tasks, Analyzer); every page reachable within one click from the navigation bar. Manual walkthrough recorded in the acceptance checklist. *(This story checks Applications and Tasks. The Analyzer link arrives with FR09a, which repeats the walkthrough; decision 39.)*
- NFR05: Automated view tests check the error and success messages. The acceptance checklist covers the empty states and the AI error. *(The AI error is checked in FR09a.)*

**Architecture notes**
- **URLs / views:** none new. Review every page from E1 (`application_list`, `application_create`, `application_update`, `application_delete`, `task_list`, `task_create`).
- **Templates:** `base.html` and every `jobs/*.html`: the same container, headings, button styles and form error display. Messages appear in one place in `base.html`. Check the wording of every empty state.
- **Models:** none.
- **Tests:** `tests/test_pages.py`. Every core page returns 200 and has the navigation links. A check that every success and error message is tested somewhere (for example, the list of messages in `docs/testing.md`, each linked to a test).

**Definition of done:** the definition of done above, plus the NFR02 manual walkthrough and the empty-state checks recorded in the acceptance checklist in `docs/testing.md`.

---

## E2: AI job description analyzer (Bonus)

### Story 2.1 · FR09a: Analyzer page and error handling

**Story points:** 3 · **Priority:** Bonus · **Owner:** Priyanka · **Branch:** `feature/fr09a-analyzer-page`

As a job seeker, I want a page where I paste a job description and get either an analysis or a clear message, so that I'm never stuck on an error page, even when the AI isn't available.

**Acceptance criteria** (PRD FR09 AC 1, 2 and 8, and NFR06)
- FR09 AC 1: An analyzer page has a text field to paste a job description.
- FR09 AC 2: A button starts the analysis. Submitting an empty field shows a validation error and does not call the AI.
- FR09 AC 8: If the AI call fails, times out or returns unusable output, a clear error message is shown and the page stays usable.
- FR09: Tests use a mocked AI response, so they pass without a key.
- NFR06: Automated test: with no API key set, every core page returns 200, and the analyzer page shows "AI not available" instead of an error page. Manual check that the app starts with no `.env` file.
- NFR02 (rest of it): the navigation bar now includes Analyzer.

**Architecture notes**
- **URL / view:** `/analyzer/` named `analyzer`, an `analyzer_view` function. GET shows the form. POST validates `AnalyzerForm` and then calls `analyzer.analyze(...)` through the module (`from jobs import analyzer`), so the test patch target works. It catches `AnalyzerError`, shows the error with `messages.error`, and re-renders with the pasted text kept. When `is_available()` is `False`, it shows the "AI not available: set GEMINI_API_KEY in .env" alert with a disabled form, and a POST makes no call. On success the result dict goes to the template as `result`; the four labelled sections come in FR09b.
- **Service:** `src/jobs/analyzer.py` with `is_available()`, `analyze(text) -> dict`, `AnalyzerError`, and the private `_generate(prompt)`. It maps all three failure types (API error, timeout or network error, unusable output) to `AnalyzerError` with the messages in architecture.md section 6. It logs the exception but never the key. `google.genai` is imported only inside `_generate` (decision 33). Settings: `GEMINI_MODEL = "gemini-3.5-flash-lite"` and `GEMINI_TIMEOUT_MS = 20_000`.
- **Form:** `AnalyzerForm` with one required textarea.
- **Template:** `jobs/analyzer.html`. Add the **Analyzer** link to the navigation bar in `base.html`.
- **Models:** none. Nothing is stored (decision 17).
- **Tests:** `tests/test_analyzer.py` and `tests/test_pages.py`.
  - View tests patch `jobs.analyzer.analyze`: an empty field makes no call, an `AnalyzerError` shows its message and keeps the text.
  - Service tests patch `jobs.analyzer._generate`: an `APIError`, a timeout, broken JSON, missing keys and all-empty lists each raise `AnalyzerError` with the right message.
  - With `@override_settings(GEMINI_API_KEY="")`: every core page returns 200 and the analyzer shows "AI not available". No test makes a network call.
- **If FR09a is ever cut:** NFR06 is still met, because the core app contains no AI code. The `tests/test_pages.py` check that every core page returns 200 still applies.

**Definition of done:** the definition of done above, plus the manual check that the app starts with no `.env` file and the NFR02 walkthrough including Analyzer, both recorded in `docs/testing.md`.

---

### Story 2.2 · FR09b: AI extraction of skills, qualifications, responsibilities and keywords

**Story points:** 5 · **Priority:** Bonus · **Owner:** Priyanka · **Branch:** `feature/fr09b-ai-extraction`

As a job seeker, I want the AI to pull the skills, qualifications, responsibilities and keywords out of a job description, so that I can tailor my CV and cover letter quickly.

**Acceptance criteria** (PRD FR09 AC 3–7)
- FR09 AC 3: The result lists the required technical skills.
- FR09 AC 4: The result lists the required qualifications.
- FR09 AC 5: The result summarizes the key responsibilities.
- FR09 AC 6: The result lists important keywords.
- FR09 AC 7: The results are shown in four labelled sections on the same page and are not saved.
- FR09: Tests use a mocked AI response, so they pass without a key.

**Architecture notes**
- **Service:** in `jobs/analyzer.py`, `_generate` builds the `genai.Client` with `HttpOptions(timeout=settings.GEMINI_TIMEOUT_MS)` as a context manager. It calls `client.models.generate_content(model=settings.GEMINI_MODEL, contents=prompt, config=GenerateContentConfig(response_mime_type="application/json", response_json_schema=SCHEMA))`. `SCHEMA` requires four string arrays: `skills`, `qualifications`, `responsibilities`, `keywords`. Add the prompt text.
- **View:** `analyzer_view` (unchanged route `/analyzer/`), passes `result` through.
- **Template:** `jobs/analyzer.html` shows four labelled sections on the same page: Technical skills, Qualifications, Key responsibilities, Keywords.
- **Models:** none. Results are not saved (decision 17).
- **Tests:** `tests/test_analyzer.py`.
  - Service tests patch `_generate` with valid JSON and check the returned dict.
  - View tests patch `analyze` with a fixed dict and check the four headings and their items on the page, and that no database rows were added.
  - No network calls.

**Definition of done:** the definition of done above, plus one real Gemini call with a sample job description recorded in `docs/testing.md` when a key is available. Without a key, record "implemented, needs key" (decision 18).

---

## E3: Follow-up reminder (Optional)

### Story 3.1 · FR10: "Follow up?" badge

> **Cut on 18 Dec 2026** (decision 42, [sprint change proposal](sprint-change-proposal.md)). Not built. The story is kept here for the next version.

**Story points:** 2 · **Priority:** Optional · **Owner:** Priyanka · **Branch:** `feature/fr10-follow-up-badge`

As a job seeker, I want a badge on applications that have been at Applied for a week or more, so that I remember to follow up with those companies.

**Gate:** build this story only if FR09 is done by about 14:00 on Day 2 (Thu 17 Dec). It is the first item cut if behind schedule.

**Acceptance criteria** (PRD FR10)
- Given an application with status Applied and an application date 7 or more days before today, then the list shows a "Follow up?" badge on it.
- Applications with any other status, or applied fewer than 7 days ago, show no badge.
- No emails or pop-up notifications are sent.

**Architecture notes**
- **URL / view:** `/` named `application_list`, `ApplicationListView` (no change).
- **Model:** a `needs_follow_up` property on `Application`: status is Applied and the application date is 7 or more days before today. It is computed, never stored, so there is no migration (decision 30).
- **Template:** `jobs/application_list.html` shows a Bootstrap badge when `needs_follow_up` is true.
- **Tests:** `tests/test_applications.py`. The boundary at 6 days (no badge) and 7 days (badge), a non-Applied status at 10 days (no badge), and the badge text on the list page.

**Definition of done:** the definition of done above.

---

## MVP

The **MVP is E1: the 8 Must stories, 20 SP** (decision 38):

S0 → FR01+FR04 → FR02+FR05 → FR03 → FR08 → FR06 → FR07 → NFR02/NFR05

Together they give a working local app. You can add, list, filter, edit and delete applications, add tasks to them and tick tasks off, and everything is saved in SQLite. That meets FR01–FR08 and NFR01–NFR05, and NFR06 holds because the core app contains no AI code. E2 (Bonus, 8 SP) is built on top. E3 (Optional, 2 SP) was cut on 18 Dec (decision 42).

**Scope change, 18 Dec 2026:** the delivered scope is E1 + E2 = 28 SP. See the [sprint change proposal](sprint-change-proposal.md).

**Cut order if behind schedule** (unchanged from [backlog.md](backlog.md)): FR10, then FR09b, then FR09a, then UI polish within NFR02/NFR05. Core features, tests and documentation are never cut.

## Task division

- **Solo project:** all stories are owned and built by **Priyanka** (decision 2): 11 planned (30 SP), 10 delivered (28 SP) after FR10 was cut. There is no team split.
- **Team rules adapted for one person:** each story still gets its own branch and pull request (decision 2). From Story 1.2 on, the branches are stacked (decision 43). Peer review is replaced by a self-review with `bmad-code-review` before merging (decision 3).
- **AI as a coding assistant:** Claude Code is used as the coding assistant (decision 4), with the BMAD agents for planning (John, PM), architecture (Winston) and implementation help. The AI proposes code, tests and documents; Priyanka decides, reviews and merges every change, and is responsible for the result. Decisions are recorded in [decisions.md](decisions.md).
- **Inside the app:** the Gemini API (FR09) is a feature of the app, not a development tool (decision 25).
