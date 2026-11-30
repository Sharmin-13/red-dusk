# Public release checklist

The public source is a new repository, not a mirror of the private server directory. A release is ready when these checks are true:

1. Run tests and lint on the exact commit to be pushed. Inspect `git status` and `git ls-files` to confirm only source, documentation, templates, and the generated seed are tracked.
2. Check every tracked text file for bot tokens, proxy credentials, private endpoints, user IDs, email addresses, and Telegram file IDs. Check the whole Git history as well as the working tree. Never add a live archive or database and then delete it in a later commit; that leaves it in history.
3. Validate `data/reddusk.seed.sqlite3` with `PRAGMA integrity_check` and row counts: 32 countries, 32 states, zero users, codes, logs, trades, roles, and media. Regenerate with `python -m scripts.create_seed_db --force` when the schema or presets change.
4. Rotate the historical proxy credential and any old BotFather token before using this public code. The old archives remain private and must not be uploaded as release assets.
5. Ensure `.env.example` contains only placeholders and `.gitignore` excludes `.env`, runtime databases, logs, backups, virtual environments, and proxy lists.
6. Confirm README, MIT license, contribution guide, code of conduct, security policy, issue templates, pull request template, and CI workflow are present. Set a short repository description, topics, and a social preview when a suitable original image exists. Do not claim complete localization or production validation until a real deployment has been exercised.
7. Create a **new public repository** under the intended account, push the audited commit, and inspect GitHub's file listing and Actions result. Configure branch protection and security alerts when the account permits them.

Repository description suggestion: “Bilingual Telegram text strategy game engine with 32 country presets, 121 units, admin controls, and SQLite.”

Topic suggestions: `telegram-bot`, `aiogram`, `strategy-game`, `text-game`, `rts`, `persian`, `open-source`, `sqlite`, `game-engine`.
