# Reflection: JobTrack

**Student:** Priyanka Shinde (solo project)
**AI tool used for development:** Claude Code, with the BMAD agents (decision 4)

This file records where AI output was **accepted**, **changed** or **rejected** while building JobTrack. Entries are added story by story. The personal reflection at the end is written by me.

## How AI was used

- **Planning:** BMAD agents drafted the brief, PRD, backlog, architecture and stories: John (PM), Winston (architect) and Mary (analyst). I made every decision, and each one is recorded in [decisions.md](decisions.md).
- **Implementation:** Amelia (the BMAD developer agent) proposed code and tests for each story, test-first. Each story is on its own branch, merged into `main` with its own merge commit (decision 46).
- **Review:** an AI reviewer checked S0 on its own, and Stories 1.2–2.2 together in one consolidated review (decisions 3 and 44). I decided which findings to fix.
- **Inside the app:** the Gemini API is a feature of the app (FR09), not a development tool (decision 25).

## Log per story

### Story 1.1 · S0: Project setup (2026-12-15 & 2026-12-16)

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

### 1. Planning

- **BMAD gives structure, but takes time.** The BMAD agents give a very structured way to build a web app, but the process is time-consuming.
- **Clear requirements come first.** The more precise my requirements were, the more time I saved with Mary (the analyst agent), and every later step became easier. A clear scope definition and project breakdown is an absolute necessity.
- **Clear scope cut the project time.** I sorted the requirements into Must and Should functional requirements, non-functional requirements, optional features and AI features. This reduced the overall project time drastically.
- **How much time to give UX design depends on the users.** In my two earlier projects, a project management tool and a study tracker, I spent a lot of time on design. Design matters for first impressions, but how much time it deserves depends on whether the tool is for customers or for my own use. JobTrack is for personal use, so I spent that time with ChatGPT and Claude refining the requirements, staging the work and planning the scope instead.
- **Decisions are recorded.** Recording each decision in decisions.md lets me explain later why the app is built the way it is.

### 2. Setup

- **Check versions first.** My machine's default Python 3.15 doesn't support Django 5.2, so I used Python 3.14.
- **External services create hidden dependencies.** Bootstrap loads from a CDN, so the app needs an internet connection.

### 3. Building

- **One branch per story.** One branch per story, built as stacked branches, kept changes separate. The agent tried to merge the setup branch straight into `main`, but I stopped it, because merging is my decision. At the end I merged the stories into `main` in story order.
- **Writing tests first.** This caught small details early, such as Django escaping quotes and apostrophes in HTML.
- **Dates depend on the time zone.** The "no future date" rule needed `Europe/Vienna` to work correctly.
- **Cutting scope mid-project is fine.** Dropping FR10 to protect the Must items kept me on schedule.

### 4. Review and verification

- **Not every review finding needs fixing.** I rejected 6 findings and recorded a reason for each, based on the architecture and the scope.
- **"Pass" must be verified.** NFR01 was marked "Pass" after only a scripted check, so I changed it to "pending" until I verified it in the browser myself.

### 5. AI feature and secrets

- **AI features need a plan for failure.** The Gemini analyzer has to handle a missing key, timeouts and errors, and it needs an internet connection.
- **Test with known data.** Sample job descriptions with known expected results are the best way to check the analyzer's output.
- **My mistake with the API key.** I pasted my Gemini key into `.env.example`, which is committed to git. It was caught and moved to `.env`, which git ignores, before anything was committed. From now on, I'll check where each secret goes and run `git status` before every commit.

### 6. Overall

The agents speed up the work, but I stay responsible for checking the results and making the decisions.

### 7. For Stage 2

The CV and cover letter feature will send personal data to an AI service, so I'll decide carefully what is shared before building it.
