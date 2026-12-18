# Testing: JobTrack

This file records the result of every story: the automated tests run and the manual checks, with pass or fail. Run the tests from the repo root with:

```text
python src/manage.py test tests
```

## Test runs per story

### Story 1.1 · S0: Project setup (`feature/s0-setup`), 2026-12-16

**Automated tests**: `python src/manage.py test tests` with Python 3.14.10 and Django 5.2.20: **7 tests, all pass**.

| Test (`tests/test_pages.py`) | Checks | Result |
|---|---|---|
| `test_home_url_is_root` | `jobs:application_list` resolves to `/` (NFR01) | Pass |
| `test_home_returns_200` | `GET /` returns 200 (NFR01) | Pass |
| `test_home_uses_base_layout` | `/` renders `jobs/home.html`, which extends `jobs/base.html` (NFR02) | Pass |
| `test_navbar_has_applications_link` | The navigation bar has an Applications link to `/` (NFR02) | Pass |
| `test_bootstrap_loaded` | Bootstrap 5.3.9 CSS and JS bundle are loaded from jsDelivr (NFR02) | Pass |
| `test_success_message_rendered` | A success message appears as `alert-success` in the base layout (NFR05) | Pass |
| `test_error_message_rendered_as_danger` | An error message appears as `alert-danger` (NFR05) | Pass |

**Manual checks**

| Check | Steps | Result |
|---|---|---|
| NFR01: install and run by following the README | In a clean folder with no `.env`, run `py -3.14 -m venv .venv` (Python 3.14.10), `pip install -r requirements.txt`, `python src/manage.py migrate` (all migrations OK), `python src/manage.py runserver`, then request `http://127.0.0.1:8000/` | Pass (scripted): HTTP 200, page titled "JobTrack" with the navigation bar. Run by the coding assistant. **Browser check by Priyanka: pending.** |
| App starts with no `.env` file | The same run as above, with no `.env` present | Pass |

## Acceptance checklist

One line per acceptance criterion that needs a manual check. Later stories add their rows here.

| Criterion | Story | How checked | Result |
|---|---|---|---|
| NFR01: following the README, the app opens at `http://127.0.0.1:8000/` | S0 | Manual run from a fresh venv (above) | Pass (scripted); browser check pending |
| NFR02 (partly): Bootstrap layout with a navigation bar; Applications link | S0 | `tests/test_pages.py` | Pass |
| NFR02: navigation includes Tasks | FR03 | | Not yet built |
| NFR02: navigation includes Analyzer; every page within one click | FR09a, NFR02/NFR05 | | Not yet built |
| NFR03: data survives a server restart | FR01+FR04, FR03 | | Not yet built |
| NFR05: empty states and the AI error are shown clearly | NFR02/NFR05, FR09a | | Not yet built |
| NFR06: the app starts with no `.env` file | S0, FR09a | Manual run (above) | Pass (S0) |

## Known bugs

| # | Bug | Found in | Status |
|---|---|---|---|
| | None known so far | | |
