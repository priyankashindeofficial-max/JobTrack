# JobTrack

A small local web app to keep track of job applications and the tasks that go with them. Built with Django 5.2, SQLite and Bootstrap 5.3. It runs on your own computer. You don't need a server or an account.

**Course:** FH Kufstein, *Notes & Todos* team project with the BMAD method. **Team:** Priyanka Shinde (solo project, decision 2).

JobTrack is my own version of the Notes & Todos app (decision 1): applications carry the notes, and tasks are the todos.

## How JobTrack meets the course requirements

| Handout requirement | Where in JobTrack | Evidence |
|---|---|---|
| Web app in Python that runs locally in the browser | Django 5.2 app in `src/`, opened at `http://127.0.0.1:8000/` | [testing.md](docs/testing.md): NFR01 check |
| Input (add an entry) | Add an application (with notes); add a task | `tests/test_applications.py`, `tests/test_tasks.py` |
| List entries | Application list (newest first, filter by status); task list | `ApplicationListTests`, `StatusFilterTests`, `TaskListTests` |
| Mark as done | Done checkbox on each task | `TaskToggleTests` |
| Store data persistently (database) | SQLite through Django models and migrations | Restart check in [testing.md](docs/testing.md) (NFR03) |
| Show saved entries automatically on start | The home page `/` is the application list | `test_home_shows_all_saved_applications` (FR05) |
| **Bonus:** AI (an LLM) in the app | Job description analyzer (Google Gemini) at `/analyzer/` | `tests/test_analyzer.py` (AI mocked) |
| BMAD planning and one branch per story | Planning documents in `docs/`; one branch per story, merged into `main` with its own merge commit (decision 46) | Git history, [stories.md](docs/stories.md) |

## Features

- **Applications:** add, list (newest first), filter by status, edit and delete. Deleting warns how many tasks go with the application.
- **Tasks:** add a task to an application, and tick it off with the Done checkbox.
- **Saved automatically:** everything is stored in SQLite (`src/db.sqlite3`) and shown again when you start the app.
- **AI job description analyzer (bonus):** paste a job description to get its technical skills, qualifications, key responsibilities and keywords. This uses the Google Gemini API and needs a free key. Without a key, the rest of the app works normally and the analyzer says "AI not available".

## Requirements

- Python 3.11 to 3.14. **Not 3.15**: Django 5.2 does not support it.
- An internet connection when you open the pages: Bootstrap is loaded from the jsDelivr CDN.
- Windows (the commands below). On macOS or Linux, use `python3.14` and `source .venv/bin/activate`.

## Run it

Run every command from the repository root:

```text
py -3.14 -m venv .venv               # any Python 3.11–3.14 works; not 3.15
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env               # optional: add your Gemini key for the analyzer
python src/manage.py migrate
python src/manage.py runserver       # open http://127.0.0.1:8000/
python src/manage.py test tests      # run the automated tests
```

The `.env` file is optional. The app starts without it. Only the AI analyzer needs `GEMINI_API_KEY`, which you can get free from Google AI Studio. Restart the server after you change `.env`.

## Project layout

- `src/`: the application (`manage.py`, the `config` project, the `jobs` app)
- `tests/`: automated tests (77, all passing)
- `docs/`: course deliverables (see below)
- `.agents/skills/`: BMAD skills from the course template (not edited)
- `.claude/skills/`, `_bmad/`: the same BMAD skills and their configuration, installed for Claude Code, the AI coding tool used (decision 4)
- `_bmad-output/`: BMAD working files from the build (sprint status, story spec, review notes)

## Documents

| Document | Content |
|---|---|
| [docs/backlog.md](docs/backlog.md) | Features with value, story points, rank and final status |
| [docs/architecture.md](docs/architecture.md) | Framework and storage choice, component diagram |
| [docs/stories.md](docs/stories.md) | Stories, acceptance criteria and task division |
| [docs/testing.md](docs/testing.md) | Test results, acceptance checklist and known bugs |
| [docs/retro.md](docs/retro.md) | Retrospective |
| [docs/decisions.md](docs/decisions.md) | Decision log |
| [docs/ai-reflection.md](docs/ai-reflection.md) | Where AI output was accepted, changed or rejected |
| [docs/prd.md](docs/prd.md), [docs/briefs/](docs/briefs/) | Optional: lean PRD and product brief |
| [docs/sprint-change-proposal.md](docs/sprint-change-proposal.md) | Scope change on 18 Dec (FR10 cut) |
