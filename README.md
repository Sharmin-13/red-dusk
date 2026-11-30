# RED DUSK

![RED DUSK strategy game artwork](assets/red-dusk-banner.png)

**A text-based, Telegram-native strategy game engine for communities that want to run their own Cold War campaign.**

**فارسی:** [راهنمای کامل فارسی](docs/README.fa.md) · **English:** this page
Created by **[Shaplier](https://t.me/shaplier)**. The public repository contains the game rules and a clean 32-country seed, with no production player records or bot credentials.

RED DUSK lives in a chat thread. Players command countries, build industry and equipment, make offers to other players, submit roleplay actions, and announce military moves. Administrators run the turns and act as referees through an in-bot control panel. The engine is intended to be forked and adapted to a community's own setting; the country and unit catalogs are plain Python data in [`db.py`](db.py).

> Project status: open beta. Automated tests cover core database transactions and the clean seed. A real Telegram deployment still requires your bot token, channel permissions, and a reachable Bot API route.

## Get started

You need Python 3.10–3.14, a Telegram bot token from [@BotFather](https://t.me/BotFather), and a server or computer that can reach Telegram's Bot API. Linux is the intended deployment platform; Windows works for development.

```bash
git clone https://github.com/Sharmin-13/red-dusk.git
cd red-dusk
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` locally. Set `BOT_TOKEN` and `INITIAL_ADMIN_IDS` (your numeric Telegram user ID). Optionally set `CHANNEL_MAIN`, `CHANNEL_NEWS`, and `CHANNEL_TWEET`. Start with `python main.py`. The database is created in `data/reddusk.sqlite3` on the first run. This file is ignored by Git. The committed [`data/reddusk.seed.sqlite3`](data/reddusk.seed.sqlite3) is a separate, generated reference database with 32 untouched countries and no users, codes, events, media, or game history.

For a Linux service, see [deployment and networking](docs/DEPLOYMENT.md). If outbound Telegram access is filtered, configure a trusted SOCKS5 or HTTP proxy with `TELEGRAM_PROXY_URL`; the bot tries a direct connection first in `auto` mode. A proxy is an operational dependency you provide, not something included in this repository.

## What players can do

- 📜 **Country sheet:** treasury, oil, steel, aluminum, tax/export income, sanctions, war, satisfaction, score, buildings, pilots, personnel, equipment, and commander.
- 🏭 **Build:** upgrade six building types and purchase units from five categories. The source catalog contains 121 named units. Custom shop items are inactive until an admin enables them for a country.
- ⚔️ **Military:** announce missile strikes, with an ammunition and shot-cost deduction; register secret land, air, or sea marches. Force manifests are kept out of public announcements and entered in a private chat.
- 🤝 **Diplomacy:** propose a resource trade that needs both countries' confirmation, buy and sell equipment, publish press statements, submit one of seven roleplay categories, and request a bank loan when eligible.
- 🪖 **Barracks:** inspect five personnel categories, five pilot levels, and categorized equipment.
- ❓ **Help and language:** `/help` has section guides in Persian and English. `/language` switches the personal menu, country sheet, barracks, and guides. Some older operational prompts still carry Persian wording; the [localization status](docs/FEATURES.md#localization-status) tracks these precisely.

The game uses real-time messages, but its economy advances when an administrator triggers a turn. It does **not** run an automatic real-time simulation or resolve battlefield combat outcomes. Marches are announcements and admin records; the human-run campaign decides their consequences.

## What administrators can do

The panel provides country registration codes, economy turns, fuel upkeep, an on/off switch for player access, OPEC price changes, country resource and building edits, sanctions and war toggles, pilots and personnel, scores, modifiers, press/media assets, roleplay review, log search, and a per-country custom-unit shop. Codes are one-time and replacement detaches the previous commander without removing the user row. Sensitive resets require a typed confirmation. The Undo history belongs to the admin who made the edit.

See the [feature and option inventory](docs/FEATURES.md) for the exact current behavior, including which features are administrative and which are manual. The [handler inventory](docs/ROUTES.md) lists every Telegram route. The [architecture and audit](docs/ARCHITECTURE.md) explains the database, transaction boundaries, known limits, and how the Iranian-server connection works.

Community owners can also read the [product overview](docs/MARKETING.md), which separates current features from possible extensions.

## In groups and channels

Add the bot to a group to use inline menus. Callbacks are evaluated against the person who taps the button. Registration codes and secret march manifests are entered in private chat. Set each announcement channel in `.env` and grant the bot permission to post there. Main receives missile announcements, news receives marches, and tweet receives press statements. Telegram channel membership alone does not give the bot permission to post; the channel administrator must grant that permission.

## Customize your campaign

Change `COUNTRIES`, `UNITS`, `BUILDINGS`, `SPECIAL`, `OPEC_MEMBERS`, and economy formulas in [`db.py`](db.py). Adjust help and player/admin flows in [`main.py`](main.py). The provided shop lets a game manager add a custom item and turn it on for selected countries without changing source. Schema changes for an existing deployed campaign need a backup and a migration plan; changing constants after players have joined does not reset their rows.

The clean seed can be regenerated with `python -m scripts.create_seed_db --force`. Do **not** point this command at a live database: `--force` replaces its target. Unit tests run with `python -m pytest -q`; lint runs with `python -m ruff check .`.

## Community and trust

Read [CONTRIBUTING.md](CONTRIBUTING.md) before sending a change, [SECURITY.md](SECURITY.md) for private vulnerability reports, and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for community expectations. The code is licensed under [MIT](LICENSE). That permits copying, adapting, and commercial use while retaining the license and copyright notice. The project's original author credit is Shaplier; a fork should preserve the notice even when it changes the game's brand.

Do not commit `.env`, live SQLite files, proxy credentials, chat IDs, logs, media file IDs, or backups. If you used a backup containing an old credential, rotate that credential before deployment. See the [release checklist](docs/RELEASE.md).

**Clone the repo. Read `db.py`. Change the countries and rules. Deploy your own campaign.**
