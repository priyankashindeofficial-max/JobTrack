# JobTrack

A small local web app to keep track of job applications and the tasks that go with them. Built with Django 5.2, SQLite and Bootstrap 5.3. It runs on your own computer. You don't need a server or an account.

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

The `.env` file is optional. The app starts without it. Only the AI analyzer needs `GEMINI_API_KEY`.

## Project layout

- `src/`: the application (`manage.py`, the `config` project, the `jobs` app)
- `tests/`: automated tests
- `docs/`: planning documents and the test record ([docs/testing.md](docs/testing.md))
