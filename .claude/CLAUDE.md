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

- `app.py` — single Flask app; all routes are defined here. Real routes (`/`, `/register`, `/login`, `/terms`, `/privacy`) just render templates. The remaining routes (`/logout`, `/profile`, `/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete`) are placeholders returning strings, labelled with the tutorial step that implements them ("Step 3", "Step 4", "Step 7–9"). Replace the placeholder in place rather than adding duplicate routes.
- `database/db.py` — currently only a comment stub (Step 1: Database Setup). It is meant to provide `get_db()` (SQLite connection with `row_factory` and foreign keys enabled), `init_db()` (`CREATE TABLE IF NOT EXISTS`), and `seed_db()` (sample dev data). The SQLite file `expense_tracker.db` is already gitignored.
- `templates/` — Jinja templates all extending `base.html` (navbar, footer, Google Fonts, links `static/css/style.css` and `static/js/main.js`). Use `url_for('<endpoint>')` for links, so endpoint function names in `app.py` (e.g. `landing`, `login`, `register`) are referenced by templates; renaming them breaks the templates.
- `static/css/style.css`, `static/js/main.js` — single shared stylesheet and script (the landing page includes a YouTube modal triggered by "See how it works").

## Notes

- `file.md` / `file.txt` are unrelated scratch files (a pasted Claude Code session transcript and a one-line text file), not project docs.
- Git: working branch convention is feature branches off `master`; no `origin` remote is configured.
