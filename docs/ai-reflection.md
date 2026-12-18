# AI Reflection: JobTrack

**Student:** Priyanka (solo project)
**AI tool used for development:** Claude Code, with the BMAD agents (decision 4)

This file records where AI output was **accepted**, **changed** or **rejected** while building JobTrack. Entries are added story by story. The personal reflection at the end is written by me.

## How AI was used

- **Planning:** BMAD agents drafted the brief, PRD, backlog, architecture and stories: John (PM), Winston (architect) and Mary (analyst). I made every decision, and each one is recorded in [decisions.md](decisions.md).
- **Implementation:** Amelia (the BMAD developer agent) proposed code and tests for each story, test-first. Each story is on its own branch and pull request.
- **Review:** an AI reviewer checks each story's changes. I decide which findings to fix (decision 3).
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

## Personal reflection

*To be written by me at the end of the project. Planned topics:*
- *where the AI saved time*
- *where its output needed checking or correcting*
- *what I would do differently next time*
