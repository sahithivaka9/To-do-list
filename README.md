# Daymark — Django To-do List

A lightweight to-do list built with Django and SQLite. Create tasks, edit them, mark them complete, delete them, and filter the list by status.

## Requirements

- Python 3.10+
- pip

## Run locally

1. Create and activate a virtual environment:
   - Windows PowerShell: `py -m venv .venv` then `.venv\Scripts\Activate.ps1`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Create the database: `python manage.py migrate`
4. Start the development server: `python manage.py runserver`
5. Open `http://127.0.0.1:8000/` in your browser.

To use Django's admin, create an administrator with `python manage.py createsuperuser` and visit `/admin/`.

## Tests

Run `python manage.py test`.

## Notes

The local SQLite database is created as `db.sqlite3` after migrations. The development `SECRET_KEY` and `DEBUG` setting in `todo_project/settings.py` are for local use only; configure secure environment-specific values before deployment. The stylesheet uses Google Fonts when internet access is available and falls back to system fonts otherwise.
