# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Spendly — a Flask expense-tracker app built as a step-by-step teaching project. Many pieces are intentionally stubbed for students to implement in later steps.

## Commands

```
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python app.py                # dev server on http://localhost:5001 (debug=True)
pytest                       # tests (pytest + pytest-flask are in requirements.txt; no tests exist yet)
pytest path/to/test_file.py::test_name   # single test
```

There is no linter or build step configured.

## Architecture

- `app.py` — single Flask app; all routes are defined here. Real routes: `/`, `/terms`, `/privacy` render templates; `/register` creates users; `/login` and `/logout` implement session auth (only `user_id` is stored in the Flask `session`). The remaining routes (`/profile`, `/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete`) are placeholders returning strings, labelled with the tutorial step that implements them ("Step 4", "Step 7–9"). Replace the placeholder in place rather than adding duplicate routes.
- `database/db.py` — SQLite data layer (Step 1, done). `get_db()` returns a connection with `sqlite3.Row` rows and `PRAGMA foreign_keys = ON` (set per connection); `init_db()` creates the `users` and `expenses` tables with `CREATE TABLE IF NOT EXISTS`; `seed_db()` inserts a demo user (`demo@spendly.com` / `demo123`) plus 8 expenses, only when `users` is empty. `app.py` calls `init_db()` and `seed_db()` at import time inside `app.app_context()`. Also exports `CATEGORIES` (the fixed category list). Use parameterized queries only. The DB file `expense_tracker.db` is created in the project root and is gitignored.
- `templates/` — Jinja templates all extending `base.html` (navbar, footer, Google Fonts, links `static/css/style.css` and `static/js/main.js`). Use `url_for('<endpoint>')` for links, so endpoint function names in `app.py` (e.g. `landing`, `login`, `register`) are referenced by templates; renaming them breaks the templates.
- `static/css/style.css`, `static/js/main.js` — single shared stylesheet and script (the landing page includes a YouTube modal triggered by "See how it works").

## Notes

- `file.md` / `file.txt` are unrelated scratch files (a pasted Claude Code session transcript and a one-line text file), not project docs.
- Git: working branch convention is feature branches off `master`; no `origin` remote is configured.
