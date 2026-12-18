---
title: "Sprint Change Proposal: JobTrack"
date: 2026-12-18
author: Priyanka (with John, bmad-agent-pm)
workflow: bmad-correct-course
status: approved
---

# Sprint Change Proposal: JobTrack (18 Dec 2026)

## 1. What changed

The plan was to build E1 on Day 1 (Wed 16 Dec) and E2 on Day 2 (Thu 17 Dec), with Friday as a buffer. On Fri 18 Dec at 17:00, only S0 (project setup) was built. That left about 7 hours to the submission deadline (Fri 18 Dec, 23:59, unchanged).

## 2. Impact

- **Remaining work:** 26 SP of the planned 28 SP (Must + Bonus) were not started.
- **What changes:** the timeline and the merge process change. The requirements for the Must and Bonus scope do not.
- **Documents affected:** [backlog.md](backlog.md) (status column), [stories.md](stories.md) (FR10 cut), [prd.md](prd.md) (scope table), [decisions.md](decisions.md) (rows 42–45), [testing.md](testing.md), and `_bmad-output/implementation-artifacts/sprint-status.yaml`.

## 3. Decision: new scope

| Item | Priority | Decision | Reason |
|---|---|---|---|
| E1: S0 and FR01–FR08, NFR01–NFR06 | Must | **Keep, all 8 stories** | This is the course's minimum app (input, list, done, storage, shown on start) and the graded core |
| E2: FR09a and FR09b, the AI analyzer | Bonus | **Keep** | The course's bonus is "AI used inside the app". This is the one bonus. |
| E3: FR10, the follow-up badge | Optional | **Cut** | It is not a course bonus and comes first in the planned cut order (decision 41) |

New total: **28 SP** (20 Must + 8 Bonus), down from 30 SP.

## 4. Process changes for the remaining time

- **Stacked branches (decision 43).** Each story still has its own branch, `feature/...`, as named in [stories.md](stories.md). Each branch starts from the previous story's branch, so the stories can be built one after another without waiting for merges. Priyanka opens one pull request per branch on GitHub and merges them into `main` in story order.
- **One consolidated review (decision 44).** Instead of a separate `bmad-code-review` for each story, the whole set of changes gets one AI review before submission. Its findings are recorded in [testing.md](testing.md).
- **AI without a key (decision 45).** No Gemini key is available yet. FR09b is delivered as "implemented, needs key" and tested with mocked responses (as decision 18 already allows). If a key is added to `.env` before submission, one real call is recorded in [testing.md](testing.md).

## 5. Unchanged

- The tests and documentation for every story (decision 24).
- The architecture ([architecture.md](architecture.md)).
- The acceptance criteria in [prd.md](prd.md) and [stories.md](stories.md).
- The submission rules: a ZIP with `.git` (without `.venv` and `db.sqlite3`), or a link to the repository.

## 6. Time plan (Fri 18 Dec)

| Time | Work |
|---|---|
| 17:00–20:30 | Build Stories 1.2 to 1.8 (E1) and 2.1 to 2.2 (E2): test first, one branch each |
| 20:30–21:00 | Consolidated AI review and fixes |
| 21:00–22:30 | Priyanka: browser checks (NFR01, NFR02, NFR03), pull requests and merges, AI reflection |
| 22:30–23:30 | Final backlog status, retro, submission on Moodle |
| 23:30–23:59 | Buffer |
