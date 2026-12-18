---
title: "Backlog: JobTrack"
created: 2026-12-16
author: Priyanka (estimates proposed by John, bmad-agent-pm; confirmed by Priyanka)
source: docs/prd.md
---

# Backlog: JobTrack

**Method (course handout):** user value is rated 1–5, and effort is in story points (1, 2, 3, 5, 8, 13). Anything above 8 points, or that can't be estimated, is split. Items are ranked with Must first, then by value against effort; on a tie, the build dependency decides the order. The ratings are the original estimates from 16 Dec 2026 and stay unchanged. Only the Status column gets updated at the end, to done, partly or not done, with a reason.

Tests and documentation are not separate rows. Every item's definition of done includes passing tests and an entry in `docs/testing.md` (see `docs/prd.md`, section 1).

| Rank | ID | Feature | User value (1–5) | Story points | Priority | Status |
|---|---|---|---|---|---|---|
| 1 | S0 | Project setup: Django project and app, Bootstrap base template with navigation, README run steps, `requirements.txt` | 2 | 2 | Must | Done |
| 2 | FR01+FR04 | Add a job application with required-field and date validation, saved in SQLite (covers NFR04) | 5 | 3 | Must | Done |
| 3 | FR02+FR05 | Organized list of all applications (newest first), shown automatically on start | 5 | 2 | Must | Done |
| 4 | FR03 | Tasks: add (required application dropdown, "Add an application first" when none exist), list with company, Done checkbox | 5 | 5 | Must | Done |
| 5 | FR08 | Filter applications by status, including an "All" option | 4 | 2 | Must | Done |
| 6 | FR06 | Edit an existing application | 4 | 2 | Must | Done |
| 7 | FR07 | Delete an application, with a confirmation warning how many related tasks will also be deleted | 4 | 2 | Must | Done |
| 8 | NFR02/NFR05 | UI polish: consistent layout, success and error messages, empty states | 3 | 2 | Must | Done |
| 9 | FR09a | AI analyzer page: paste and submit a job description; clear error when there is no key or the call fails (FR09 AC 1, 2, 8; NFR06) | 4 | 3 | Bonus | Done |
| 10 | FR09b | AI extraction of skills, qualifications, responsibilities and keywords, shown in an organized layout (FR09 AC 3–7) | 4 | 5 | Bonus | Done (tested with mocked AI, and one real Gemini call passed; decision 47) |
| 11 | FR10 | "Follow up?" badge on applications that have been at Applied for 7 or more days (counted from the application date) | 2 | 2 | Optional | Not done: cut on 18 Dec to protect the deadline; Optional and first in the cut order (decision 42) |

**Totals:** Must = 20 SP · Bonus = 8 SP · Optional = 2 SP · **All = 30 SP**

**Splits:** FR09 was split into FR09a and FR09b because it couldn't be estimated as one item while the AI provider and key were uncertain. FR09a gives a working, testable page (and meets NFR06) even if no key is ever available.

**Scope change, 18 Dec 2026:** FR10 was cut. Delivered scope is Must + Bonus = 28 SP (decision 42, [sprint change proposal](sprint-change-proposal.md)).

**Cut order if behind schedule:** FR10, then FR09b, then FR09a, then UI polish within NFR02/NFR05. Core features, tests and documentation are never cut.
