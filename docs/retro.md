# Retrospective: JobTrack

**Date:** Fri 18 Dec 2026. **Delivered:** 10 of 11 backlog items, 28 of 30 SP. That is all of the Must scope (FR01–FR08, NFR01–NFR06) plus the bonus (FR09, the AI analyzer). FR10 (Optional) was cut. The final status of each item is in [backlog.md](backlog.md).

## What worked

- **Planning first.** The brief, PRD, backlog, architecture and stories were written on Day 1. When building started, every story already listed its URLs, models, templates and tests. That is why 9 stories could be built in one afternoon without design questions.
- **Tests first.** Each story's tests were written before the code and failed before they passed. That caught real mistakes early, for example a message test that expected unescaped quotes.
- **Cutting scope on purpose.** When time ran short, the cut followed the order agreed in advance (FR10 first). It was recorded in a [sprint change proposal](sprint-change-proposal.md) and decisions 42–45, instead of leaving half-built features.
- **AI review.** The review of all changes found a real time-zone bug before submission: on macOS or Linux, a valid "today" could be rejected around midnight. It was fixed and tested.
- **Keeping AI optional.** All AI code is in one module, so the app and all tests work without a key (NFR06).

## What did not work

- **The schedule.** The plan was to build E1 on Day 1 and E2 on Day 2. In practice, only the project setup (S0) was done by Friday afternoon, and everything else was built on the last day. That left no time for the per-story code reviews. They were replaced by one consolidated review (decision 44).
- **Python version.** The machine's default Python (3.15) is too new for Django 5.2. The venv had to be built with Python 3.14 (decision 26).
- **No pull requests.** Because of the time, the story branches were stacked (decision 43) and merged into `main` at the end with one merge commit per story, not through GitHub pull requests (decision 46). The history still shows one branch per story, but there is no pull-request review trail.
- **No Gemini key.** FR09 could only be tested with mocked responses. One real call is still open (decision 45).

*Priyanka: add your own view here, for example why Day 2 slipped and what you would plan differently.*

## Content of the next version

- **FR10:** a "Follow up?" badge for applications at Applied for 7 or more days (cut from this version, decision 42).
- Editing and deleting single tasks (out of scope, decision 14).
- Saving AI analysis results with the application they belong to (decision 17).
- Bootstrap served locally, so the pages are styled without internet.
- One real Gemini call recorded in `docs/testing.md` once a key is available.
