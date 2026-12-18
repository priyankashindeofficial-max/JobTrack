# AI Reflection: JobTrack

**Student:** Priyanka Shinde (solo project)
**AI tool used for development:** Claude Code, with the BMAD agents (decision 4)

This file records where AI output was **accepted**, **changed** or **rejected** while building JobTrack. Entries are added story by story. The personal reflection at the end is written by me.

## How AI was used

- **Planning:** BMAD agents drafted the brief, PRD, backlog, architecture and stories: John (PM), Winston (architect) and Mary (analyst). I made every decision, and each one is recorded in [decisions.md](decisions.md).
- **Implementation:** Amelia (the BMAD developer agent) proposed code and tests for each story, test-first. Each story is on its own branch, merged into `main` with its own merge commit (decision 46).
- **Review:** an AI reviewer checked S0 on its own, and Stories 1.2–2.2 together in one consolidated review (decisions 3 and 44). I decided which findings to fix.
- **Inside the app:** the Gemini API is a feature of the app (FR09), not a development tool (decision 25).

## Log per story

### Story 1.1 · S0: Project setup (2026-12-16)

**Accepted**
- The Django project scaffold (`src/config`, `src/jobs`), settings, URL setup, base template with the navigation bar, and the tests in `tests/test_pages.py`. All of it follows the architecture and decisions 26–28, 37 and 39.
- The README run steps and the pinned `requirements.txt`.

**Changed**
- **Python version:** this machine defaults to Python 3.15, which Django 5.2 does not support, so I told the AI to build the venv with `py -3.14`.
- **After the AI review, 5 findings were fixed:**
  - error messages now show as red alerts, with a test for it
  - a test checks that the Bootstrap JavaScript loads
  - the README now says the pages need an internet connection, because Bootstrap loads from a CDN
  - `DJANGO_SECRET_KEY` is now listed in `.env.example`
  - the NFR01 check in `testing.md` had been marked "Pass" after only a scripted check; it was changed to "browser check pending" until I confirm it myself
- **One finding deferred to FR01:** the time zone used for the "no future date" check.

**Rejected**
- **5 review findings were rejected:** small cosmetic issues, things already planned for later stories, and adding integrity hashes to the CDN links, which is not needed for a local app. The reasons are in the story's review log.

### Scope change, Fri 18 Dec (John, bmad-agent-pm)

**Accepted**
- John proposed keeping all Must items and the AI analyzer as the one bonus, and cutting FR10. This was recorded in the [sprint change proposal](sprint-change-proposal.md) and decisions 42–45.

**Changed**
- **Merging:** the AI tried to merge the setup branch straight into `main`. That was stopped, because merging is my decision. Instead, the stories were built on stacked branches (decision 43). At the end I asked for them to be merged into `main` in story order, with one merge commit each (decision 46).

### Stories 1.2–2.2: the application, tasks and AI analyzer (18 Dec, Amelia, bmad-agent-dev)

**Accepted**
- The models, forms, views, templates and 77 tests for FR01–FR09, written test-first, one branch per story.
- The Gemini integration in `jobs/analyzer.py`. The installed SDK (google-genai 3.10.0) was checked against the architecture before use.

**Changed**
- **Tests corrected during the build:**
  - a message test expected `"` where the page correctly shows `&quot;`
  - a timeout test used `httpx`, which is not installed, and was switched to Python's `TimeoutError`
  - an apostrophe in a test result had to be compared in its HTML-escaped form
- **After the consolidated AI review, 4 findings were fixed:**
  - the time zone for the "no future date" rule (`Europe/Vienna` and `timezone.localdate()`)
  - the analyzer's form messages
  - a missing no-key check for two pages
  - a redundant guard in the task form, which was removed

**Changed (key handling)**
- When I added my Gemini key, I first pasted it into `.env.example` by mistake, and that file is committed. The AI spotted this before anything was committed, moved the key to `.env` (git-ignored), and restored `.env.example`. One real analysis then worked.

**Rejected**
- **One review finding was rejected:** that a missing package or other errors are shown as a timeout. The architecture specifies this behaviour, and the real cause is logged.

## Personal reflection

*To be written by me at the end of the project. Planned topics:*
- *where the AI saved time*
- *where its output needed checking or correcting*
- *what I would do differently next time*
