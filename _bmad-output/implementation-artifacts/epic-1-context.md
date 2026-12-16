# Epic 1 Context: Core tracker

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Give a job seeker a local web app where they can record job applications, see them as an organized list (newest first), filter by status, edit and delete them, and track tasks for each one. Data is saved in SQLite between runs. This epic is the MVP. It works on its own, with no AI code.

## Stories

- Story 1.1: S0 Project setup
- Story 1.2: FR01+FR04 Add an application, saved in SQLite
- Story 1.3: FR02+FR05 Organized list, shown on start
- Story 1.4: FR03 Tasks linked to applications
- Story 1.5: FR08 Filter by status
- Story 1.6: FR06 Edit an application
- Story 1.7: FR07 Delete an application, with a task-count warning
- Story 1.8: NFR02/NFR05 UI polish, messages and empty states

## Requirements & Constraints

- Runs locally only: following the README (venv, install, migrate, runserver) opens the app at `http://127.0.0.1:8000/`. No server or account.
- The app must start with no `.env` file. The core app contains no AI code.
- Bootstrap layout with a navigation bar. Every page is reachable within one click.
- Required fields are validated, and invalid forms keep the user's input and show errors next to the fields. Application dates in the future are rejected.
- Clear success and error messages through Django `messages`, shown in one place in the base template.
- Data survives a server restart (manual check recorded in `docs/testing.md`).
- Definition of done for every story: the ACs pass, tests are in `tests/` and pass with `python src/manage.py test tests` (along with all earlier tests), a self-review with `bmad-code-review` is done, and the result is recorded in `docs/testing.md`.

## Technical Decisions

- Django 5.2.20 (LTS), Python 3.11–3.14. The venv is built with `py -3.14`, because Django 5.2 doesn't support 3.15, this machine's default.
- Layout: `src/manage.py`, the `src/config/` project, and one `src/jobs/` app. Tests go in the root `tests/` package (with `__init__.py`). There is no `jobs/tests.py`. Every command runs from the repo root.
- SQLite at `src/db.sqlite3` (git-ignored), through models and migrations.
- Settings: `load_dotenv(BASE_DIR.parent / ".env")`, `GEMINI_API_KEY` from env (default empty), `SECRET_KEY` from `DJANGO_SECRET_KEY` with a dev default, `DEBUG = True`, `ALLOWED_HOSTS = ["127.0.0.1", "localhost"]`.
- `requirements.txt` pinned: Django==5.2.20, google-genai==3.10.0, python-dotenv==1.2.4. `.env.example` is committed with `GEMINI_API_KEY=`.
- Standard MTV. Validation lives in models and forms, views stay thin, and CRUD uses generic class-based views.
- Routes live in `jobs/urls.py` with `app_name = "jobs"`. Templates use `{% url "jobs:<name>" %}` and never hard-code paths. `/` is `application_list`.
- Every write is a POST with CSRF, then a redirect. A GET never changes data. An unknown `pk` returns 404.
- Models: `Application` (`Status` TextChoices, `no_future_date` validator on the field, `ordering = ["-application_date", "-id"]`) and `Task` (FK with CASCADE, `related_name="tasks"`, `ordering = ["done", "-id"]`).
- Templates are in `jobs/templates/jobs/` and extend `base.html` (Bootstrap 5.3.9 from jsDelivr). The only JavaScript is the Done checkbox's auto-submit.
- Tests use Django `TestCase` and `Client`, one file per area. Docstrings cite the FR or NFR IDs.

## UX & Interaction Patterns

- The navigation bar grows story by story: Applications (S0), Tasks (FR03), Analyzer (FR09a).
- Empty states: "No applications yet" with an add link, "No applications with this status", and "Add an application first" on the task form.
- Delete confirmation page: "This will also delete N related task(s)." Cancel is a link, never a POST.

## Cross-Story Dependencies

- S0's placeholder home view at `/` (`application_list`, `jobs/home.html`) is replaced by `ApplicationListView` in FR02+FR05 under the same name.
- FR01's "shown in the list" is tested in FR02+FR05.
- FR06 reuses FR01's form and validator. FR07 relies on FR03's CASCADE foreign key.
- E2 and E3 build on E1's base layout and list.
