---
title: "Architecture: JobTrack (lean)"
type: architecture-spine
paradigm: Django MTV (model, template, view), one app
status: final
created: 2026-12-16
updated: 2026-12-16
author: Priyanka (with Winston, bmad-agent-architect)
sources: [docs/prd.md, docs/backlog.md, docs/decisions.md, docs/briefs/brief-Job_Tracker-2026-12-16/addendum.md]
---

# Architecture: JobTrack (lean)

This note fixes the technical decisions every story must follow. Requirements live in [prd.md](prd.md) and are not repeated here. Architecture decisions are rows 26–37 in [decisions.md](decisions.md). The working notes behind this document are in `docs/architecture/architecture-Job_Tracker-2026-12-16/.memlog.md`.

## 1. Framework and storage choice

| Choice | What | Why |
|---|---|---|
| Framework | **Django 5.2 LTS** (5.2.20), server-rendered HTML | The course allows Django. Django's built-in ORM, migrations, forms, validation, messages and test runner cover FR01–FR08 and NFR04/NFR05 without extra libraries. 5.2 is the long-term support release (supported until April 2028) and runs on Python 3.10–3.14, which fits the "Python 3.11+" rule. Django 6.x needs Python 3.12 or later. |
| Python | **3.11–3.14**; the venv is built with **3.14** | Django 5.2 does not support Python 3.15, which is this machine's default, so the README creates the venv with `py -3.14`. |
| Storage | **SQLite** (`src/db.sqlite3`), through Django models and migrations | Required by FR04. It needs no server or setup, data survives a restart (NFR03), and it is Django's default. The file is git-ignored. |
| UI | **HTML templates + Bootstrap 5.3** (5.3.9, from the jsDelivr CDN) | Required stack. A shared base template with a navigation bar covers NFR02. There is no JavaScript framework and no build step. |
| AI (bonus) | **Google Gemini API** through the **`google-genai`** SDK (3.10.0), model **`gemini-3.5-flash-lite`** | Decision 25 chose Gemini. This model is stable and on the free tier, and Google recommends it for new projects. Extracting lists from a job description does not need a bigger model. |

## 2. Component diagram

```mermaid
flowchart LR
    B["Browser<br/>(Bootstrap pages)"] -->|HTTP GET / POST| U["config/urls.py<br/>+ jobs/urls.py"]
    U --> V["jobs/views.py"]
    V --> F["jobs/forms.py<br/>(ModelForms, AnalyzerForm)"]
    V --> T["jobs/templates/jobs/*.html<br/>(extend base.html)"]
    F --> M["jobs/models.py<br/>Application, Task"]
    V --> M
    M -->|Django ORM| DB[("SQLite<br/>src/db.sqlite3")]
    V -->|"analyze(text)"| A["jobs/analyzer.py<br/>(only module that uses the AI)"]
    A -->|"google-genai SDK, HTTPS, 20 s timeout"| G(["Google Gemini API<br/>gemini-3.5-flash-lite"])
    S["config/settings.py"] -.->|reads| E[".env<br/>GEMINI_API_KEY"]
    A -.->|key, model, timeout| S
```

**Dependency rule:** views may use forms, models, templates and `analyzer`. Forms may use models. `analyzer` uses only settings and the SDK: it never touches the models or the database. Models depend on nothing in the app. Nothing outside `analyzer.py` imports `google.genai`.

## 3. Project and folder structure

```text
Job Application Tool/          # repo root: run every command from here
├─ src/                        # all application code (course rule)
│  ├─ manage.py
│  ├─ config/                  # Django project: settings.py, urls.py, wsgi.py, asgi.py
│  ├─ jobs/                    # the one Django app
│  │  ├─ models.py             # Application, Task
│  │  ├─ forms.py              # ApplicationForm, TaskForm, AnalyzerForm
│  │  ├─ views.py
│  │  ├─ urls.py
│  │  ├─ analyzer.py           # Gemini service module (FR09)
│  │  ├─ admin.py
│  │  ├─ migrations/
│  │  └─ templates/jobs/       # base.html + one template per page
│  └─ db.sqlite3               # created by migrate; git-ignored
├─ tests/                      # all automated tests (course rule)
│  ├─ __init__.py              # required for test discovery
│  ├─ test_applications.py     # FR01, FR02, FR05, FR06, FR07, FR08, FR10
│  ├─ test_tasks.py            # FR03
│  ├─ test_analyzer.py         # FR09, NFR06
│  └─ test_pages.py            # NFR02 navigation, NFR06 "core pages return 200 with no key"
├─ docs/
├─ .env.example                # committed: GEMINI_API_KEY=
├─ .env                        # not committed
├─ requirements.txt
└─ README.md
```

The app has **no `jobs/tests.py`**. Delete the one `startapp` creates, because a `tests` module inside the app would clash with the root `tests/` package.

## 4. Models

```mermaid
erDiagram
    APPLICATION ||--o{ TASK : "has (cascade delete)"
    APPLICATION {
        int id PK
        string company_name
        string job_title
        string location
        date application_date
        string status
        text notes
    }
    TASK {
        int id PK
        string title
        int application_id FK
        bool done
    }
```

**Application**

| Field | Django field | Rule |
|---|---|---|
| `company_name`, `job_title`, `location` | `CharField(max_length=200)` | Required |
| `application_date` | `DateField(default=date.today, validators=[no_future_date])` | The validator is on the model field, so the add form (FR01) and the edit form (FR06) share it |
| `status` | `CharField(max_length=20, choices=Status.choices, default=Status.APPLIED)` | `Status` is a `TextChoices` with values `applied`, `interview`, `offer`, `rejected`, `withdrawn` and the labels from the PRD |
| `notes` | `TextField(blank=True)` | Optional |

- `Meta.ordering = ["-application_date", "-id"]` (FR02: newest first, with a stable order on equal dates).
- `needs_follow_up` is a property: status is Applied and the application date is 7 or more days before today (FR10). It is computed, never stored.

**Task**

| Field | Django field | Rule |
|---|---|---|
| `title` | `CharField(max_length=200)` | Required |
| `application` | `ForeignKey(Application, on_delete=models.CASCADE, related_name="tasks")` | Required dropdown. Deleting an application deletes its tasks (decision 13). |
| `done` | `BooleanField(default=False)` | |

- `Meta.ordering = ["done", "-id"]`: open tasks first, then newest.
- There is no model for AI results (decision 17).

## 5. URLs and views

Every route is in `jobs/urls.py` with `app_name = "jobs"`. Templates use `{% url "jobs:<name>" %}` and never hard-coded paths.

| URL | Name | View | Methods | FR / NFR |
|---|---|---|---|---|
| `/` | `application_list` | `ApplicationListView` (ListView) | GET; `?status=<value>` filters, a missing or unknown value means All | FR02, FR05, FR08, FR10 |
| `/applications/new/` | `application_create` | `ApplicationCreateView` (CreateView) | GET, POST | FR01, FR04, NFR04 |
| `/applications/<int:pk>/edit/` | `application_update` | `ApplicationUpdateView` (UpdateView) | GET, POST | FR06 |
| `/applications/<int:pk>/delete/` | `application_delete` | `ApplicationDeleteView` (DeleteView) | GET shows the confirmation with `task_count`; POST deletes | FR07 |
| `/tasks/` | `task_list` | `TaskListView` (ListView, `select_related("application")`) | GET | FR03 |
| `/tasks/new/` | `task_create` | `TaskCreateView` (CreateView) | GET, POST; with no applications it shows "Add an application first" and does not render the form | FR03 |
| `/tasks/<int:pk>/toggle/` | `task_toggle` | `task_toggle` (function) | **POST only**; sets `done` from the checkbox, redirects to `task_list` | FR03 |
| `/analyzer/` | `analyzer` | `analyzer_view` (function) | GET shows the form; POST validates and calls `analyzer.analyze` | FR09, NFR06 |

**Rules for every view**

- Each write is a POST with a CSRF token, followed by a redirect (POST, redirect, GET). A GET request never changes data.
- Success and error banners use Django's `messages` framework, shown in `base.html` (NFR05).
- Validation lives in the model and form classes, not in views or templates. An invalid form re-renders with field errors and keeps the user's input (FR01).
- An unknown `pk` returns Django's 404.
- The Done checkbox sits in a small form that submits when it changes (`onchange="this.form.submit()"`). This is the app's only JavaScript.
- The navigation bar in `base.html` links to Applications (`/`), Tasks (`/tasks/`) and Analyzer (`/analyzer/`) (NFR02).

## 6. AI analyzer (FR09): isolation and error handling

**One module:** `src/jobs/analyzer.py` is the only code that knows Gemini exists. Its public interface:

| Name | Meaning |
|---|---|
| `is_available() -> bool` | `True` when `settings.GEMINI_API_KEY` is not empty |
| `analyze(text: str) -> dict` | Returns `{"skills": [...], "qualifications": [...], "responsibilities": [...], "keywords": [...]}`, each a list of strings. On any failure it raises `AnalyzerError`. |
| `AnalyzerError(Exception)` | Carries a message that is safe to show the user |
| `_generate(prompt: str) -> str` | Private. The only function that calls the SDK. Tests patch it. |

**SDK call (as built in `_generate`)**

- Package: `google-genai==3.10.0`. `from google import genai` and `from google.genai import types` are imported **inside the function**, so the rest of the app still loads if the package or the key is missing.
- Client: `genai.Client(api_key=settings.GEMINI_API_KEY, http_options=types.HttpOptions(timeout=settings.GEMINI_TIMEOUT_MS))`, used as a context manager so connections close.
- Call: `client.models.generate_content(model=settings.GEMINI_MODEL, contents=prompt, config=types.GenerateContentConfig(response_mime_type="application/json", response_json_schema=SCHEMA))`. `SCHEMA` is a JSON schema object with the four string-array keys, all required.
- Settings: `GEMINI_MODEL = "gemini-3.5-flash-lite"` and `GEMINI_TIMEOUT_MS = 20_000` (the SDK's timeout is in **milliseconds**, checked against the installed 3.10.0).

**Error handling.** `analyze()` turns every failure into an `AnalyzerError`, so views never see an SDK or network exception.

| Failure | Caught as | Message shown |
|---|---|---|
| API error (bad key, quota, server) | `google.genai.errors.APIError` (base of `ClientError` and `ServerError`) | "The AI analysis failed. Please try again later." |
| Timeout or network error | Any other `Exception` from the call (timeouts come from the HTTP client, not `APIError`) | "The AI service did not respond in time. Please try again." |
| Unusable output | JSON does not parse, a key is missing, a value is not a list of strings, or all four lists are empty | "The AI returned an unusable result. Please try again." |

The exception is logged with `logging.getLogger(__name__).exception(...)`, and the key is never logged. The view catches `AnalyzerError`, shows its message with `messages.error`, and re-renders the page with the pasted text kept (FR09 AC 8).

**No key (NFR06).** When `is_available()` is `False`, `GET /analyzer/` returns 200 with an "AI not available: set GEMINI_API_KEY in .env" alert and a disabled form, and a POST makes no call and shows the same alert. Every other page works the same with or without a key. The app starts with no `.env` file.

**Flow:** an empty textarea fails `AnalyzerForm` validation, so no call is made (AC 2). Valid text leads to `analyze()`, and the results render in four labelled sections on the same page (Technical skills, Qualifications, Key responsibilities, Keywords). Nothing is saved (AC 3–7).

## 7. Testing approach

- **Framework:** Django's `django.test.TestCase` and test `Client`, run with `python src/manage.py test tests`. Each test gets a fresh test database, so the real `db.sqlite3` is never touched.
- **Layout:** one file per area (section 3). Test names say what they check, and their docstrings cite the FR or NFR ID (for example `test_future_date_rejected  # FR01, NFR04`).
- **Coverage per story:** model and form validation (required fields, future date), view status codes, redirects, messages and empty states, filtering, the cascade delete and its task count, the Done toggle (and that a GET to it does not change data), and the FR10 badge boundary at 6 and 7 days.
- **AI is always mocked. No test makes a network call.**
  - View tests patch `jobs.analyzer.analyze` with `unittest.mock.patch`, returning a fixed dict or raising `AnalyzerError`. Views call `analyzer.analyze(...)` through the module (`from jobs import analyzer`) so this patch target works.
  - Service tests patch `jobs.analyzer._generate`, returning fixed JSON text: valid JSON, broken JSON, missing keys, all-empty lists. They also make it raise an `APIError` or a timeout, to test the error mapping.
  - NFR06 tests use `@override_settings(GEMINI_API_KEY="")` and check that every core page returns 200 and the analyzer page shows "AI not available".
- **Manual checks** (NFR01, NFR03, the NFR02 walkthrough, one real Gemini call when a key exists) are recorded in `docs/testing.md`.

## 8. Configuration and secrets

| Item | Rule |
|---|---|
| `.env` | At the repo root and git-ignored (already in `.gitignore`). It contains `GEMINI_API_KEY=...`. It is optional: the app runs without it. |
| `.env.example` | Committed, with `GEMINI_API_KEY=` and no value (already allowed by `!.env.example` in `.gitignore`). |
| Loading | `settings.py` calls `load_dotenv(BASE_DIR.parent / ".env")` (`python-dotenv`), then `GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")`. |
| `SECRET_KEY` | `os.environ.get("DJANGO_SECRET_KEY", "<dev-only insecure default>")`. A local-only app, so a dev default is acceptable. |
| `DEBUG` / hosts | `DEBUG = True`, `ALLOWED_HOSTS = ["127.0.0.1", "localhost"]`. Local only (NFR01). |
| Never committed | `.env`, `.venv/`, `db.sqlite3`, `__pycache__/` (all already in `.gitignore`). |

**`requirements.txt`** (pinned):

```text
Django==5.2.20
google-genai==3.10.0
python-dotenv==1.2.4
```

**README run steps** (Windows, from the repo root; on macOS or Linux use `python3.14` and `source .venv/bin/activate`):

```text
py -3.14 -m venv .venv               # any Python 3.11–3.14 works; not 3.15
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env               # optional: add your Gemini key for the analyzer
python src/manage.py migrate
python src/manage.py runserver       # open http://127.0.0.1:8000/
python src/manage.py test tests      # run the automated tests
```

## 9. Deferred and out of scope

- **Deployment, production settings, static file collection:** out of scope (local only, PRD section 5).
- **Authentication and multiple users:** out of scope.
- **Editing or deleting single tasks, and saving AI results:** out of scope (decisions 14 and 17).
- **Pagination of the lists:** not needed for one user's data. Revisit if a list ever passes about 100 rows.
- **Continuous integration:** not required by the course. The tests run locally before each pull request.
- **Retries or rate limiting for Gemini:** one attempt per click. The error message tells the user to try again.
