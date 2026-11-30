# RED DUSK — a strategy campaign that lives in a Telegram conversation

RED DUSK gives a community a playable, editable Cold War strategy engine: countries, industry, military procurement, diplomacy, roleplay, and a human-run command desk, all through a text bot. It was created by **Shaplier** ([@shaplier](https://t.me/shaplier)). This repository provides source code and a clean campaign seed for people who want to run and adapt their own instance.

## What is RED DUSK?

Players receive a country and use Telegram menus to manage it. A country has a treasury, oil, steel, aluminum, taxes, exports, public satisfaction, sanctions, war status, buildings, troops, pilots, equipment, and scores. A player can expand production, purchase units, propose trades, place market listings, issue statements, submit roleplay actions, and announce a strike or deployment. The experience is text based: there is no graphics client, map renderer, or separate app to install.

The campaign has **32 country presets** and **121 named built-in units** across ground, air defense, air, naval, and munitions catalogs. Its political setting and unit catalog are starting material. A host can change them to suit a different fictional world or ruleset. The bot gives a community a persistent state and a common interface; administrators still decide when a turn advances and how story and battlefield outcomes are judged. That distinction is useful for groups that want rules and records without surrendering creative control to an automatic simulation.

RED DUSK works in private chats and supports inline menus in groups. It can publish selected events to separate Telegram channels when a host supplies channel IDs and grants posting rights. A public military announcement contains the route and timing, while the force manifest is sent to administrators and recorded privately. Players must enter secret details and registration codes in a private chat with the bot.

## The engine under the hood

| Layer | Implementation | What it does |
| --- | --- | --- |
| Bot | Python 3.10+, aiogram 3 | Long polling, inline buttons, commands, and multi-step forms |
| State | SQLite through aiosqlite | Country state, equipment, trades, scores, media references, and logs |
| Economy | Python game rules | Tax and export income, production, OPEC, parliament, bank effects, loans, and modifiers |
| Operations | Single Linux process with systemd example | Restarts the poller and retries direct or configured proxy connections |
| Configuration | Local environment variables | Token, admin bootstrap, optional channels, database path, and proxy |

Critical trade and market transfers use SQLite write transactions with a final balance check. A whole-country turn, its event log, and its Undo record now commit together. These measures prevent duplicate settlement and partial turns in the tested flows. They are not a promise that every operator action is reversible: some older admin edits still record their Undo separately, and an old Undo can overwrite later work. The [architecture audit](ARCHITECTURE.md) states those limits plainly so a host can operate the game responsibly.

## Player experience

- **📜 Country Sheet:** Read government status, economy, resources, income, buildings, barracks, equipment, score, modifiers, and commander in one live profile. Long sheets are split into Telegram messages.
- **🏭 Build:** Upgrade six kinds of buildings, including the oil refinery, steel and aluminum production, engineering school, aviation academy, and central bank. Buy eligible units from five catalogs. An admin can add a custom shop item and activate it for selected countries.
- **⚔️ Military:** Select an owned munition, target country, target point, and count. The bot deducts ammunition and shot cost before making an optional public announcement. Register land, air, and sea deployments with a private force manifest. Battle resolution remains a campaign decision for human administrators.
- **🤝 Diplomacy:** Offer resource trades that both countries must approve. Review pending offers, sell and buy equipment through the market, publish statements, submit a role or scenario for evaluation, and request a game loan after meeting the bank requirement.
- **🪖 Barracks:** View five personnel categories, pilot levels one through five, and owned equipment grouped by service.
- **❓ Help:** Read explanations of the country sheet, building, military, diplomacy, barracks, statements, roleplay, and rules. Use `/language` to select Persian or English for the main menus, profile, barracks, and guides.

The economy is **turn based**, even though messages and player decisions happen in real time. There is no automatic combat engine, scheduled movement, or continuously ticking simulation. A host can choose the pace that fits the community: a daily decision window, a weekly campaign night, or a custom season.

## Administrator control

- **🎮 Game Control:** Generate one-time country codes, see active codes in a private chat, grant a turn to all countries, deduct equipment upkeep, pause player actions, set the game oil price, and manage custom shop items. A replacement code invalidates older unused codes for that country and detaches its previous commander.
- **📋 Countries:** Review a sheet and edit resources, buildings and caps, faction, government fields, personnel, pilots, equipment, modifiers, and scores. Inspect submitted roles and set parliament state. Many edits produce an Undo button for the administrator who made them.
- **⚔️ Events:** Assign optional Telegram videos to announcement types, manage the statement blacklist, and inspect army event records. Video failure falls back to text where possible.
- **📊 Economy:** Review scores and trade history, browse logs by type, and search records.
- **🔐 Security:** Reset a country, detach a commander, or wipe game activity only after typing the specified confirmation phrase. These are operational tools; a host should still keep backups.
- **↩️ Undo:** Review the latest Undo records for the current admin and confirm a rollback with a second tap. A turn's saved fields include loan and parliament state plus pilot and personnel rows.

This panel gives a community manager practical control inside Telegram. It reduces routine database work and allows a referee to coordinate a story, while the source stays available for a developer who wants deeper changes.

## Why a community might adopt it

### A game in the conversation

Players use the messenger where the group already organizes. They do not need a separate web account or client build. The host still needs a Telegram bot token, a server or computer, and an outbound route to the Bot API. An optional proxy may be necessary on a filtered host.

### Rules that can be changed

The main rules and catalogs are in `db.py`, while menus and Telegram handlers are in `main.py`. A developer can alter country presets, resource numbers, unit prices, production, scoring, or text. A game manager can add and activate custom items through the shop without editing a Python file. A major change to an existing campaign database may require a migration; cloning the project starts a new, clean instance.

### A human referee with software support

The bot calculates turns and records transactions. Administrators still judge roleplay, assign scores, and interpret battles. This is a good fit for communities that want a structured simulation but value moderation, negotiation, and player-created stories.

### Persian and English access

The start flow, top-level menus, country sheet, barracks, and help articles support both languages. The nested operator and player prompts are still being translated; English-only communities should review that path before launch. The current localization state is tracked in [the feature inventory](FEATURES.md#localization-status). The project welcomes translation contributions.

### An inspectable codebase

The bot, economic formulas, and SQLite schema are visible. The clean seed is generated from source and contains no player accounts or private campaign history. There is no license key or required vendor service in the code. MIT licensing permits forks and commercial adaptations that keep the copyright and license notice.

### A defined operating model

The included Linux service example and deployment guide explain how to start one polling process. Because the server initiates Bot API requests, the host does not need an incoming webhook port. Network reachability is still essential. The bot first tries a direct route in `auto` mode, then a host-configured proxy if one exists. It contains no working proxy credential and no public proxy scraping. Channel announcements require the bot to have posting rights.

## Fork and deploy

1. **Clone:** Copy the repository and create a Python environment. Install the dependencies listed in `requirements.txt`.
2. **Adapt:** Read `db.py` and edit `COUNTRIES`, `UNITS`, `BUILDINGS`, and the economy rules. Revise `main.py` help and prompts to match your campaign. Use the admin shop for limited additions after deployment.
3. **Run:** Create a local `.env` with a fresh `BOT_TOKEN` and your `INITIAL_ADMIN_IDS`. Set optional channel and proxy values. Run `python main.py` directly for a trial, then use the supplied systemd unit for a Linux host. Follow [the deployment guide](DEPLOYMENT.md) for permissions and reachability checks.

These are short setup steps for a developer familiar with Python. A stable public launch also needs a working Telegram route, bot and channel permissions, moderation rules, backups, and a test campaign. The source is a customizable engine, not a hosted service.

## Data safety in practical terms

The public seed has country presets and initial game state, with **zero users, registration codes, roles, trades, market listings, media IDs, event logs, or Undo history**. None of the supplied live databases or credentials are part of this repository. A running instance creates its own private SQLite file, which is ignored by Git.

Routine turns, construction, trading, and market operations update a live game's records. Administrators can explicitly delete individual roleplay and log entries. Country reset clears that country's mutable game state. Player kick removes the country assignment but keeps the user row. A full wipe clears runtime game activity and reseeds country state while keeping admin user rows. There is no `/purge` command in this version. The reset paths and Undo limits are spelled out in [the feature inventory](FEATURES.md#data-lifecycle). Hosts should back up their runtime database before major interventions.

## Technical summary and extensions

The implementation uses Python `asyncio`, aiogram 3, aiosqlite, SQLite WAL, and an aiogram memory-backed form state. It is designed for **one polling process** attached to one local database. Form state does not survive a process restart, although committed game state does. Optional media is referenced through Telegram file IDs and may need to be uploaded again when a host changes bots.

A fork could add another country set, a new unit or building category, a campaign-specific scoring rubric, a full localization catalog, automated season schedules, a web dashboard, webhook delivery, or a Telegram Mini App. These are extensions to build; they are not present in the current release. The clean schema and text menus make a modest, understandable starting point for them.

## Creator and contact

RED DUSK was created by **Shaplier**. Contact: [@shaplier](https://t.me/shaplier). Source, issue tracker, and contribution guidance: [GitHub repository](https://github.com/Sharmin-13/red-dusk). The public release is an **open beta** until deployment and complete English flow checks are finished.

**Clone the repo. Read `db.py`. Change the countries and rules. Deploy your campaign.**
