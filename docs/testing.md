# Testing: JobTrack

This file records the result of every story: the automated tests run and the manual checks, with pass or fail. Run the tests from the repo root with:

```text
python src/manage.py test tests
```

## Summary (final, 18 Dec 2026)

- **Automated tests:** 77 tests in `tests/` (`test_pages.py`, `test_applications.py`, `test_tasks.py`, `test_analyzer.py`), **all pass** with Python 3.14.10 and Django 5.2.20. The AI is always mocked, so no test needs a key or the internet. One real Gemini call was also made and passed (see Story 2.2).
- **Manual and scripted checks:** see the acceptance checklist at the end. The checks in a real browser are marked with who did them.
- **Delivered scope:** S0, FR01–FR08 and NFR01–NFR06 (Must), and FR09 (Bonus). FR10 (Optional) was cut (decision 42).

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
| NFR01: install and run by following the README | In a clean folder with no `.env`, run `py -3.14 -m venv .venv` (Python 3.14.10), `pip install -r requirements.txt`, `python src/manage.py migrate` (all migrations OK), `python src/manage.py runserver`, then request `http://127.0.0.1:8000/` | Pass (scripted): HTTP 200, page titled "JobTrack" with the navigation bar. Run by the coding assistant. **Browser check by Priyanka: done on 18 Dec (see the acceptance checklist).** |
| App starts with no `.env` file | The same run as above, with no `.env` present | Pass |

### Story 1.2 · FR01+FR04: Add an application (`feature/fr01-fr04-add-application`), 2026-12-18

**Automated tests**: `tests/test_applications.py` (`AddApplicationTests`), 9 tests. Full suite: **16 tests, all pass**.

| Test | Checks | Result |
|---|---|---|
| `test_form_page_loads` | The add form returns 200 (FR01) | Pass |
| `test_valid_post_saves_redirects_and_shows_message` | A valid POST saves the application, redirects to `/` and shows "Application for … at … added." (FR01, FR04) | Pass |
| `test_each_required_field_empty_is_rejected` | Company, job title, location, date and status each give "This field is required." and save nothing (FR01, NFR04) | Pass |
| `test_input_kept_on_error` | The other input is kept after an error (FR01) | Pass |
| `test_future_date_rejected` | Tomorrow's date gives "The application date cannot be in the future." (FR01, NFR04) | Pass |
| `test_today_is_accepted` / `test_date_defaults_to_today` | Today is valid and is the default (FR01) | Pass |
| `test_notes_optional` | Notes may be empty (FR01) | Pass |
| `test_status_offers_five_choices_with_applied_preselected` | Exactly Applied, Interview, Offer Received, Rejected, Withdrawn; Applied preselected (FR01) | Pass |

### Story 1.3 · FR02+FR05: Organized list, shown on start (`feature/fr02-fr05-application-list`), 2026-12-18

**Automated tests**: `tests/test_applications.py` (`ApplicationListTests`), 5 tests. Full suite: **21 tests, all pass**. `tests/test_pages.py` now checks `jobs/application_list.html`, because the S0 placeholder `home.html` was removed.

| Test | Checks | Result |
|---|---|---|
| `test_table_shows_all_columns` | Company, job title, location, date (dd.mm.yyyy) and status are shown (FR02) | Pass |
| `test_newest_date_first_and_ties_by_id` | Newest date first; equal dates show the newest created first (FR02) | Pass |
| `test_empty_state` | "No applications yet" with a link to the add form (FR02) | Pass |
| `test_home_shows_all_saved_applications` | `/` lists every saved application (FR05) | Pass |
| `test_added_application_appears_in_list` | After adding, the new row and the success message are shown (FR01, decision 40) | Pass |

### Story 1.4 · FR03: Tasks linked to applications (`feature/fr03-tasks`), 2026-12-18

**Automated tests**: `tests/test_tasks.py`, 12 tests, and `tests/test_pages.py` (Tasks link). Full suite: **34 tests, all pass**.

| Test | Checks | Result |
|---|---|---|
| `test_valid_task_saved_and_listed` | A task with a title and application is saved, listed, and "Task "…" added." is shown (FR03) | Pass |
| `test_no_applications_shows_message_and_no_form` | No applications: "Add an application first" with a link, and no form (FR03) | Pass |
| `test_no_applications_post_saves_nothing` | No applications: a POST saves nothing (FR03) | Pass |
| `test_missing_title_rejected` / `test_missing_application_rejected` | Each required field gives "This field is required." and saves nothing (FR03, NFR04) | Pass |
| `test_application_dropdown_lists_applications` | The application is a dropdown of existing applications (FR03) | Pass |
| `test_list_shows_title_company_and_checkbox` | The list shows the title, company and Done checkbox (FR03) | Pass |
| `test_empty_state` | "No tasks yet" with a link to add one (NFR05) | Pass |
| `test_tick_marks_done` / `test_untick_marks_not_done` | Ticking saves done and shows it checked; unticking saves not done (FR03) | Pass |
| `test_get_changes_nothing` | A GET to the toggle URL returns 405 and changes nothing (FR03) | Pass |
| `test_unknown_task_404` | An unknown task returns 404 (FR03) | Pass |
| `test_navbar_has_tasks_link` | The navigation bar links to Tasks (NFR02) | Pass |

### Story 1.5 · FR08: Filter by status (`feature/fr08-status-filter`), 2026-12-18

**Automated tests**: `tests/test_applications.py` (`StatusFilterTests`), 6 tests. Full suite: **40 tests, all pass**.

| Test | Checks | Result |
|---|---|---|
| `test_filter_offers_all_plus_five_statuses` | The filter offers "All" plus the five statuses (FR08) | Pass |
| `test_each_status_filters` | Each status shows only matching applications (FR08) | Pass |
| `test_all_shows_everything` / `test_unknown_value_shows_everything` | "All", or an unknown value, shows every application (FR08) | Pass |
| `test_selected_status_stays_selected` | The chosen status stays selected after filtering (FR08) | Pass |
| `test_no_match_message` | "No applications with this status", separate from "No applications yet" (FR08) | Pass |

### Story 1.6 · FR06: Edit an application (`feature/fr06-edit-application`), 2026-12-18

**Automated tests**: `tests/test_applications.py` (`EditApplicationTests`), 6 tests. Full suite: **46 tests, all pass**.

| Test | Checks | Result |
|---|---|---|
| `test_form_prefilled` | The edit form shows the current values (FR06) | Pass |
| `test_valid_change_saved_and_shown` | A valid change is saved and shown in the list with "… updated." (FR06) | Pass |
| `test_empty_required_field_rejected_and_unchanged` | An empty required field is rejected and the stored record is unchanged (FR06, NFR04) | Pass |
| `test_future_date_rejected_and_unchanged` | A future date is rejected by the same validator as FR01, and the record is unchanged (FR06, NFR04) | Pass |
| `test_unknown_id_404` | An unknown id returns 404 (FR06) | Pass |
| `test_list_has_edit_link` | Each row links to its edit form (FR06) | Pass |

### Story 1.7 · FR07: Delete an application (`feature/fr07-delete-application`), 2026-12-18

**Automated tests**: `tests/test_applications.py` (`DeleteApplicationTests`), 7 tests. Full suite: **53 tests, all pass**.

| Test | Checks | Result |
|---|---|---|
| `test_get_shows_confirmation_and_deletes_nothing` | Delete first shows a confirmation page; a GET deletes nothing (FR07) | Pass |
| `test_warning_with_task_count` | With 2 tasks: "This will also delete 2 related task(s)." (FR07) | Pass |
| `test_no_warning_without_tasks` | With 0 tasks there is no task warning (FR07) | Pass |
| `test_post_deletes_application_and_tasks` | Confirming deletes the application and its tasks (cascade) and shows "… deleted." (FR07) | Pass |
| `test_cancel_is_a_link_back_to_list` | Cancel is a link to the list, so it cannot delete (FR07) | Pass |
| `test_unknown_id_404` | An unknown id returns 404 for GET and POST (FR07) | Pass |
| `test_list_has_delete_link` | Each row links to its delete confirmation (FR07) | Pass |

### Story 1.8 · NFR02/NFR05: UI polish, messages and empty states (`feature/nfr02-nfr05-ui-polish`), 2026-12-18

**Automated tests**: `tests/test_pages.py` (`CorePagesTests`, `FormErrorMessageTests`), 4 tests. Full suite: **57 tests, all pass**.

| Test | Checks | Result |
|---|---|---|
| `test_every_core_page_returns_200_with_navigation` | All 6 core pages return 200, use `base.html` and show the Applications and Tasks links (NFR02) | Pass |
| `test_every_page_has_one_heading` | Each page has exactly one `<h1>` (NFR02) | Pass |
| `test_application_form_error_banner` / `test_task_form_error_banner` | An invalid form shows "Please correct the errors below." as a red alert, as well as the field errors (NFR05) | Pass |

**Every user message and the test that checks it (NFR05)**

| Message | Where | Test |
|---|---|---|
| "Application for … at … added." | Add application | `test_valid_post_saves_redirects_and_shows_message` |
| "Application for … at … updated." | Edit application | `test_valid_change_saved_and_shown` |
| "Application for … at … deleted." | Delete application | `test_post_deletes_application_and_tasks` |
| "Task "…" added." | Add task | `test_valid_task_saved_and_listed` |
| "Please correct the errors below." | Any invalid form | `test_application_form_error_banner`, `test_task_form_error_banner` |
| "This field is required." | Field error | `test_each_required_field_empty_is_rejected`, `test_missing_title_rejected`, `test_missing_application_rejected` |
| "The application date cannot be in the future." | Field error | `test_future_date_rejected`, `test_future_date_rejected_and_unchanged` |
| "No applications yet" | Empty list | `ApplicationListTests.test_empty_state` |
| "No applications with this status" | Filter with no match | `test_no_match_message` |
| "No tasks yet" | Empty task list | `TaskListTests.test_empty_state` |
| "Add an application first" | Task form with no applications | `test_no_applications_shows_message_and_no_form` |
| "This will also delete N related task(s)." | Delete confirmation | `test_warning_with_task_count` |

### Story 2.1 · FR09a: Analyzer page and error handling (`feature/fr09a-analyzer-page`), 2026-12-18

**Automated tests**: `tests/test_analyzer.py`, 12 tests, and `tests/test_pages.py` (Analyzer page and link). Full suite: **69 tests, all pass**. The AI is always mocked, and no test makes a network call.

| Test | Checks | Result |
|---|---|---|
| `test_page_has_text_field_and_button` | A textarea for the job description and an Analyze button (FR09 AC 1, 2) | Pass |
| `test_empty_field_shows_error_and_makes_no_call` | An empty field gives "This field is required." and the AI is not called (FR09 AC 2) | Pass |
| `test_ai_error_shows_message_and_keeps_text` | An AI failure shows a red message, and the page keeps the pasted text (FR09 AC 8) | Pass |
| `NoKeyTests` (3 tests) | With no key: "AI not available: set GEMINI_API_KEY in .env", a disabled form, no call on POST, and every core page returns 200 (NFR06) | Pass |
| `AnalyzerServiceErrorTests` (6 tests) | API error, timeout, broken JSON, missing key, a value that is not a list of strings, and all-empty lists each give the right `AnalyzerError` message; the key never appears in the log (FR09 AC 8) | Pass |
| `test_every_core_page_returns_200_with_navigation` | Now includes the Analyzer page and the Analyzer link (NFR02) | Pass |

### Story 2.2 · FR09b: AI extraction (`feature/fr09b-ai-extraction`), 2026-12-18

**Automated tests**: `tests/test_analyzer.py` (`AnalyzerResultViewTests`, `AnalyzerServiceTests`), 6 tests. Full suite: **75 tests, all pass**. The AI is mocked, and no test makes a network call.

| Test | Checks | Result |
|---|---|---|
| `test_four_labelled_sections_shown` | Technical skills, Qualifications, Key responsibilities and Keywords are shown with their items (FR09 AC 3–7) | Pass |
| `test_result_not_saved` | The analysis adds no database rows (FR09 AC 7) | Pass |
| `test_empty_section_says_none_found` | An empty section says "None found." | Pass |
| `test_valid_json_returns_four_lists` | Valid JSON becomes the four lists, trimmed, with blank items dropped (FR09 AC 3–6) | Pass |
| `test_prompt_contains_job_description` | The prompt contains the job description and names the four lists | Pass |
| `test_generate_calls_sdk_with_settings_and_schema` | The SDK client gets the key, the timeout in milliseconds, the model and the four-list JSON schema (mocked client) | Pass |

**Real Gemini call (18 Dec 2026, free-tier key in `.env`, model `gemini-3.5-flash-lite`): Pass.** A sample job description ("Junior Python Developer, Kufstein…") was analyzed in 9.8 s. The result had all four lists filled correctly:
- **Technical skills:** Python, Django, SQL, REST APIs, Git, Docker
- **Qualifications:** Bachelor's degree in computer science or similar; 1+ year experience with Python and Django; good English skills; good German skills
- **Key responsibilities:** build and maintain Django web applications; write automated tests; review code with the team
- **Keywords:** agile, Scrum, Junior Python Developer, Kufstein

The key was never committed: `.env` is git-ignored (decision 47).

### Consolidated AI review of Stories 1.2–2.2 (`fix/review-findings`), 2026-12-18

One AI review of all changes since S0 (decision 44). 5 findings: 4 fixed, 1 rejected. Full suite after the fixes: **77 tests, all pass**.

| # | Finding | Verdict | Action |
|---|---|---|---|
| 1 | `date.today()` with `TIME_ZONE = "UTC"`: on macOS or Linux, Django sets the process time zone to UTC, so around midnight a valid "today" in Austria could be rejected as a future date | Real, medium | Fixed: `TIME_ZONE = "Europe/Vienna"`; the validator and the default use `timezone.localdate()` (migration 0003); new test `test_future_check_uses_local_date` |
| 2 | Every non-API exception (also a missing package) is shown as "did not respond in time" | Low; this matches the architecture (section 6), and the real cause is logged | Rejected |
| 3 | With no key, an empty POST shows a field error under the disabled form; the analyzer form had no "Please correct the errors below." banner | Real, low | Fixed: with no key the form is never validated; an invalid analyzer form shows the banner; tests added |
| 4 | The no-key test left out the edit and delete pages | Real, low | Fixed: `NoKeyTests.test_core_pages_return_200` now covers all 7 core pages |
| 5 | The test for "no applications, POST saves nothing" did not exercise the extra guard in `TaskCreateView.post` | Real, low | Fixed by removing the redundant guard: with no applications, form validation already blocks the save, and the test checks that |

### End-to-end check of the final branch, 2026-12-18

This is a scripted run by the coding assistant: a clean export of the final branch, with no `.env` and a fresh `py -3.14` venv (Python 3.14.10). It ran `pip install -r requirements.txt` and `python src/manage.py migrate` (`jobs` 0001 and 0002 OK). 0003 was added afterwards by the review fixes. It then started `runserver`.

| Check | Result |
|---|---|
| NFR01: following the README, the app opens at the server address | Pass: every page returned HTTP 200 |
| NFR02: `/`, `/applications/new/`, `/tasks/`, `/tasks/new/` and `/analyzer/` each show the Applications, Tasks and Analyzer links | Pass |
| FR01 / FR03 through the real forms (with CSRF): add an application, then add a task for it | Pass: redirected to the list with the success message |
| NFR03 / FR04: stop the server, start it again, then check that the application and the task are still listed | Pass |
| NFR06: the app starts with no `.env`, and the analyzer says "AI not available" | Pass |

## Acceptance checklist

The checks that are not fully covered by the automated tests. "Scripted" means the coding assistant ran the check against a real running server (see the end-to-end check above). "Browser" means Priyanka checked it by hand.

| Criterion | Story | How checked | Result |
|---|---|---|---|
| NFR01: following the README (venv, install, migrate, runserver), the app opens at `http://127.0.0.1:8000/` | S0 | Scripted from a fresh `py -3.14` venv (S0 and the final branch) | Pass (scripted). Browser: ☑ Priyanka, 18 Dec: app opened at `http://127.0.0.1:8000/` |
| NFR02: Bootstrap layout; the navigation bar has Applications, Tasks and Analyzer; every page within one click | S0, FR03, FR09a, NFR02/NFR05 | `CorePagesTests` + scripted walkthrough of all pages | Pass. Browser walkthrough: ☑ Priyanka, 18 Dec: Applications, Tasks and Analyzer each opened in one click |
| NFR03 / FR04: an application and a task are still there after the server is stopped and restarted | FR01+FR04, FR03 | Scripted: added through the real forms, server restarted, both still listed | Pass. Browser: ☑ Priyanka, 18 Dec: 3 applications added (one edited), 1 task added and ticked Done; after a server restart all were still listed |
| NFR05: empty states ("No applications yet", "No applications with this status", "No tasks yet", "Add an application first") and the AI error are clear | NFR02/NFR05, FR09a | Automated (message table under Story 1.8) | Pass |
| NFR06: the app starts with no `.env` file, every core page works, and the analyzer says "AI not available" | S0, FR09a | `NoKeyTests` + scripted run with no `.env` | Pass |
| FR09: one real Gemini call with a sample job description | FR09b | Real call with a free-tier key (see Story 2.2) | Pass |

## Known bugs

| # | Bug | Found in | Status |
|---|---|---|---|
| — | No open bugs known. The 4 real issues found by the AI review were fixed (see "Consolidated AI review" above). | | |

**Known limitations (by design, not bugs):**
- The pages load Bootstrap from the jsDelivr CDN, so without internet they work but are unstyled.
- Single tasks cannot be edited or deleted (decision 14).
- The analyzer needs a Gemini key in `.env`. Without one it shows "AI not available" (NFR06).
