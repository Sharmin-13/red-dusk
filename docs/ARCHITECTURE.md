# Architecture and audit notes

RED DUSK is a single-process Python bot using aiogram 3 for Telegram updates and FSM dialogs, aiosqlite for a local SQLite database, and long polling for delivery. `main.py` owns the menus, state transitions, and notifications; `db.py` contains presets, schema, game calculations, and persistence. `config.py` loads runtime values from the environment.

```text
Telegram player/admin → long-polling aiogram dispatcher → handler and FSM
                                                    ↓
                                           SQLite game tables
                                                    ↓
                                  optional main/news/statement channels
```

## Data model

The clean database contains 32 `countries` rows, 32 `c_state` rows, one `c_meta` row and six `c_build` rows per country, and the default `oil_price` setting. Runtime tables include `users`, `access_codes`, `c_units`, `c_pilots`, `c_personnel`, `trades`, `market`, `roles`, `scores`, `score_entries`, `modifs`, `custom_units`, `custom_builds`, `shop_country_items`, `event_logs`, `war_events`, `media_assets`, `tweet_blacklist`, and `undo_log`.

The seed is built from source constants by `scripts/create_seed_db.py` and checks its own row counts and SQLite integrity. It is not a cleaned copy of a live database. The runtime database path is set with `DATABASE_PATH` and is ignored by Git. SQLite WAL mode supports read access while writes occur; database writes are serialized with `BEGIN IMMEDIATE` for the critical economic paths.

## Findings from the supplied backups

The two November migration archives had identical SHA-256 hashes. The smaller October archive was an earlier snapshot. The migration archive contained a Linux virtual environment, multiple live SQLite copies, logs, proxy lists, and an embedded proxy credential and proxy-worker address in configuration. The extracted source was used for review; these operational files and all live databases were excluded from the public tree.

The latest live SQLite file passed `PRAGMA quick_check` and contained 32 countries, 42 users (3 admin accounts and 25 assigned players), 41 registration-code rows, 181 event logs, 227 Undo rows, 18 war records, 9 trades, and 10 media IDs. These counts establish why publishing that database would disclose real activity. No live row was copied into `data/reddusk.seed.sqlite3`.

The source review found and corrected several defects:

- The build-menu callback used `bu_` while its handler listened for `bd_`, so tapping a unit had no matching handler.
- The missile-strike menu filtered by an air-defense-only shot-cost list; none of the 19 built-in munition items could be selected. The per-shot cost now derives from each munition package, and custom munitions require an explicit shot cost.
- Trade confirmation lacked a final balance check, pending-status guard, and locked transaction. Repeated or simultaneous confirmations could settle more than once or make a balance negative.
- Market listings and purchases did not reject nonpositive quantities/prices; simultaneous buyers had no write lock.
- Registration-code replacement left old active codes in place; its cleanup code was unreachable after `return`. Code replacement is now one locked operation, and codes use `secrets` randomness.
- The old all-country yield opened separate connections for pilot/personnel modifiers while holding a write transaction. That could lock the database. The calculation now runs on one connection for all countries and rolls back on failure.
- The new all-country turn captures its snapshot, applies the turn, and writes its Undo record and event log in the same write transaction.
- The original Undo for a turn omitted loan repayment, parliament state, and rows added or removed from pilot/personnel tables. The snapshot now includes all of these.
- Duplicate `set_building_level` and `clear_media` definitions obscured which implementation ran; the unused definitions were removed.
- A hard-coded SOCKS5 credential and a worker URL containing the Bot API token in a query target were in the operational source. The public code uses only local environment configuration and direct/explicit proxy modes.
- The help claimed an implemented shop, full bilingual UI, and `/purge` behavior that the code did not actually contain. Shop activation was implemented; the remaining localization limit and absence of purge are documented instead of advertised away.
- The player building menu omitted the engineering school even though the purchase logic supported it. The market offered unowned catalog units as sale choices. Custom activated munitions were absent from the strike menu. These menus now reflect what the engine can actually use.
- The administrator's building-level editor also omitted the engineering school. It now lists all six standard building types.
- Numeric input rejected non-finite decimal values but could overflow to a non-finite Python float during conversion. It now rejects values outside the finite float range before they reach economic setters.
- Country reset left live market listings and pending trades connected to cleared resources. It now closes those offers in the reset transaction. A full wipe removes non-admin accounts and restores the default oil price and active state.
- Several admin text forms crashed on photo or video updates. They now reject non-text input. Custom Undo labels are escaped before Telegram HTML rendering, and failed level/cap restores keep their Undo entry available.
- Admin back-navigation callbacks and player economy callbacks were not all guarded at the entry point. Menu navigation now checks the administrator role, and gameplay callbacks require a registered, unblocked country. The public help and language screens remain available before registration.
- A typed administrator building-cap change lacked an Undo entry, and stale cap buttons could dereference missing form state. Typed changes now create Undo, and stale buttons prompt the administrator to select a building again.
- The turn-preview screen duplicated only part of the economic formula and could misstate results when modifiers, energy, or parliament rules applied. It now runs the actual turn calculation in a write transaction, reads the sample result, and rolls back every change before returning it.
- The custom-production form now rejects negative or non-finite values and invalid level caps in both the UI and database layer. Reset and kick confirmations now distinguish a completed action from a missing country or commander.
- Parliament state is administrator-supplied text. The display now escapes it before Telegram HTML parsing, while score categories are checked against the fixed catalog before editing.
- Custom shop items now validate their scope, category, finite costs, positive package size, and Telegram callback-safe name in the database layer. A duplicate name can no longer replace an existing item or silently inherit its activation.
- The statement form silently ended when no announcement channel was configured; it now saves the statement event and tells the player that channel delivery is disabled.
- Registration through a valid country code previously reset a blocked account's flag. Blocked accounts now leave the invitation untouched, and newly generated codes use 16 random letters and digits.
- Missile and march records were written by a background task after the player received a success message. Missile deductions and primary war/event records now share one write transaction. March records share another transaction. Both commit before confirmation; only optional Telegram publication and administrator notifications stay in the background. Dynamic equipment names are escaped in HTML barracks messages.

## Network path on a filtered Linux server

Long polling makes outbound HTTPS requests from the VPS to `api.telegram.org` for `getUpdates`, `sendMessage`, and other Bot API calls. A server in Iran may be unable to complete that outbound route. The original deployed code tried a hard-coded paid SOCKS5 proxy and then scraped public SOCKS5 lists. It also contained a Cloudflare Worker test and a session class that was not used by the final polling loop. Therefore the archive does not prove that a direct, proxy-free connection worked in production.

The public version uses `CONNECTION_MODE=auto` to test direct Bot API access first, then `TELEGRAM_PROXY_URL` if configured. `direct` requires direct reachability; `proxy` requires an explicit proxy. The configured proxy must itself be reachable from the server and have outbound access to Telegram. SOCKS5 authentication stays in `.env` and should be protected by file permissions. The code does not scrape or test third-party public proxy lists, and it does not send Bot API tokens through a `?url=` parameter. A route's availability changes by host and date, so test it from the actual target VPS before enabling the service.

## Security and operational limits

The Bot API token from any old deployment must be rotated if it might have been exposed. The embedded proxy credential in the original configuration must also be rotated with the provider; removing it from this new repository does not revoke the old value. Keep `.env` outside Git and readable only by the service user. Restrict the runtime SQLite file and backups. Configure admins with `INITIAL_ADMIN_IDS`; leave `ADMIN_BOOTSTRAP_CODE` blank unless there is a concrete enrollment need. Registration code entry and secret force manifests belong in private chat.

The all-country turn and its Undo record share one transaction. Missile deductions and primary war/event records are atomic; march records also commit together. The later missile barracks snapshot is a separate optional log and can fail without undoing the strike. Other UI Undo operations do not all share one transaction with their original admin mutation, and applying an older Undo after subsequent game changes can overwrite newer state. There is no distributed lock for two bot processes. Run exactly one polling process per bot and back up the SQLite file before large admin edits. A bot cannot guarantee Telegram delivery to a channel; the game state is committed before an optional announcement is sent. Some failed media sends fall back to text, while other delivery failures are written only to process logs. Media file IDs can expire or become invalid on a different bot token. Code lists, code generation, roleplay records, log inspection, and destructive reset/kick controls are restricted to private chats to avoid exposing sensitive information or confirmations in a group.

The roleplay/war system is semi-automatic. It records and announces, while human administrators interpret outcomes and assign scores. Country names and unit specifications are a game catalog, not claims of historical accuracy.
