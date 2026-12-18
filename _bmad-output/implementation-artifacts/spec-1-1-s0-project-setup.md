---
title: 'Story 1.1 · S0: Project setup'
type: 'chore'
created: '2026-12-16'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
context: ['{project-root}/docs/architecture.md', '{project-root}/docs/stories.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** JobTrack has no code yet. A job seeker cannot install it or open it in a browser, and later stories have no Django project, app, base layout or test package to build on.

**Approach:** Scaffold the Django 5.2.20 project as docs/architecture.md and decisions 26–28, 37 and 39 describe: `src/manage.py`, `src/config/`, and the `src/jobs/` app with `app_name = "jobs"`. Add a placeholder home view at `/` named `application_list` that renders `jobs/home.html`, which extends a Bootstrap 5.3.9 `base.html` with a navigation bar (Applications link only) and a messages area. Also add the root `tests/` package with `test_pages.py`, a pinned `requirements.txt`, `.env.example`, a README with the run steps, and `docs/testing.md` with an acceptance checklist. Build the venv with `py -3.14`. Branch: `feature/s0-setup`. Done means the ACs pass, `python src/manage.py test tests` passes, and the result is recorded in `docs/testing.md`.

</frozen-after-approval>

## Implementation Notes

- Settings: `BASE_DIR = src/`, `load_dotenv(BASE_DIR.parent / ".env")`, `GEMINI_API_KEY` defaults to empty, `SECRET_KEY` from `DJANGO_SECRET_KEY` with a dev default, `DEBUG = True`, `ALLOWED_HOSTS = ["127.0.0.1", "localhost"]` (Django's test client host `testserver` is allowed automatically during tests), SQLite at `src/db.sqlite3`.
- No `jobs/tests.py` and no models. `jobs/models.py` is kept empty, ready for FR01.
- Tests: `/` returns 200, uses `jobs/home.html` and `jobs/base.html`, shows the navbar with an Applications link to `/`, and links Bootstrap 5.3.9. Messages are rendered in the base template.
- TDD: wrote `tests/test_pages.py` first. It failed with 6 errors (no route), then all 6 passed after the scaffold.
- Scaffolded with `django-admin startproject config src` and `startapp jobs`. Deleted `jobs/tests.py`. Rewrote `settings.py` per decision 37. `config/urls.py` includes `jobs.urls`. Kept `admin/`, Django's default and not in the nav.
- `base.html`: the Applications link is active when `request.path` matches. Messages map Django's `error` tag to Bootstrap `danger`. The Bootstrap JS bundle is loaded for the navbar toggler and dismissible alerts.
- NFR01 check: a clean copy in the scratchpad with no `.env` and a fresh `py -3.14` venv. Install, migrate and runserver gave HTTP 200 at `http://127.0.0.1:8000/`. Recorded in `docs/testing.md`.
- Files: `requirements.txt`, `.env.example`, `README.md`, `docs/testing.md`, `src/manage.py`, `src/config/*`, `src/jobs/*`, `tests/__init__.py`, `tests/test_pages.py`.

## Review Triage Log

Blind Hunter, 11 findings:

1. Message tags: only `error` mapped, and the error path was untested. **low, patched.** `MESSAGE_TAGS` in settings, the template uses `level_tag`, and an error-alert test was added. `debug` is below the default `MESSAGE_LEVEL`, so it was never shown anyway.
2. The messages test bypasses the middleware and context processor. **low, rejected.** The wiring is Django's default settings, and FR01 exercises messages through real views.
3. The Bootstrap JS bundle was untested. **low, patched.** An assertion was added to `test_bootstrap_loaded`.
4. The CDN needs internet, and there is no SRI. **medium, patched (README note).** SRI was rejected (low): local single-user app, pinned version.
5. `TIME_ZONE = "UTC"` vs local date. **maybe-false, deferred** to FR01 (see deferred-work.md). `date.today()` follows the OS clock, not `TIME_ZONE`.
6. NFR01 marked Pass before the browser check. **medium, patched.** Now "Pass (scripted); browser check pending".
7. No automated no-`.env` test. **low, rejected.** It is planned for NFR06 in FR09a (`override_settings(GEMINI_API_KEY="")`).
8. `DJANGO_SECRET_KEY` was undocumented. **low, patched.** It is in `.env.example` as a commented line.
9. Boilerplate imports and mixed quotes in generated files. **low, rejected.** Cosmetic, and the files are Django-generated.
10. Brittle navbar assertion and repeated `reverse()`. **low, rejected.** The exact markup is intended. The `reverse()` in `test_home_url_is_root` is the assertion itself.
11. Favicon 404. **low, rejected.** Log noise only.
