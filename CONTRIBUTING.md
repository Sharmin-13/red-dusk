# Contributing to RED DUSK

Thanks for helping improve the game. Shaplier is the original creator. Keep the project usable by people who run a Telegram community as well as by developers who modify the engine.

## Before you open a pull request

1. Check existing issues and discuss a large rule change before implementing it. A change to the 32-country baseline may affect the assumptions of existing campaigns.
2. Create a branch from `main`. Keep each pull request focused and describe its player or admin impact.
3. Run `python -m pytest -q` and `python -m ruff check .`. Add a regression test when you fix a data-integrity bug or change an economy formula.
4. Update English and Persian documentation when you change a visible feature. Do not call a flow fully translated if nested screens still contain untranslated text.
5. Use only synthetic test data. Never attach a live SQLite file, Telegram token, registration code, chat ID, proxy URL with credentials, logs, or screenshots showing private conversations.

## Code layout

- `db.py`: country and unit catalogs, schema, economy, transactions, and game persistence.
- `main.py`: Telegram handlers, menus, FSM steps, admin guard, and channel announcements.
- `config.py`: environment-only configuration.
- `tests/`: database and handler regressions with temporary SQLite files.
- `scripts/create_seed_db.py`: reproducible clean database generation.

Use parameterized SQL. For a read-modify-write operation, take a write lock before reading and commit once after all related rows have changed. Keep user-provided Telegram text escaped when it is sent with HTML parsing. Do not add public proxy scrapers or hard-coded bot addresses to the repository.

## Pull request description

Explain the behavior before and after, how you tested it, and any database migration step. If a change affects the economy, include the numerical example you used. Link an issue when one exists.

By contributing, you agree that your contribution is distributed under the repository's MIT license and that the original Shaplier copyright notice is retained.
