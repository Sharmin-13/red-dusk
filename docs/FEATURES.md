# Feature and option inventory

This list describes the implementation in `main.py` and `db.py` as it stands. It distinguishes automated calculations from operations that a human admin initiates or judges.

## Player menu

| Menu | Current behavior |
| --- | --- |
| Country Sheet (`pm_sheet`) | Shows the selected country, president, economy, sanctions, satisfaction, score, info, money/oil/steel/aluminum, income streams, active buildings and yields, personnel, pilots, owned units, score entries, permanent modifiers, and commander. Long sheets are split into messages. |
| Build (`pm_build`) | Building upgrades deduct resources and respect per-country caps. Five unit categories are ground, air defense, air, naval, and munitions. Each unit has its own package quantity and cost. Country and faction catalogs determine eligibility. Custom units require per-country shop activation. |
| Military (`pm_war`) | Missile strike selects a target, owned category-m item, point, and positive count; shot cost and ammunition are deducted. March records type, origin, destination, ETA, and a private manifest. The public news announcement has no manifest. No automatic combat resolution or movement clock exists. |
| Diplomacy (`pm_diplo`) | A two-country trade exchanges money, oil, steel, or aluminum after both parties confirm. A locked final balance check prevents a second settlement. Pending offers can be cancelled. The black market lists owned units and transfers the listing once on payment. Statements accept text, photo, or video. Roleplay submissions are stored for admin scoring. A level-2 bank unlocks a $100M two-turn loan. |
| Barracks (`pm_barr`) | Lists personnel categories, pilot levels, and owned equipment. |
| Help (`pm_help`) | Section guides for sheet, building, military, diplomacy, barracks, statement, roleplay, and rules. |

Country presets: 32. Built-in named units: 121 (38 ground, 12 air-defense, 38 air, 14 naval, 19 munitions). Building types: refinery, steel complex, aluminum works, engineering school, aviation academy, central bank. Personnel: militia, conscripts, snipers, special forces, elite forces. Roleplay/score categories: economic, internal, external, security, senate, assassination, battle.

### Economy rules

- Administrators trigger a turn; there is no timed auto-yield.
- Tax is sampled between each country's configured range. Central Bank level 1 raises the tax calculation by 10%.
- Sanctions remove export income unless Bank level 3 preserves 20%; war multiplies exports by 0.75. Parliament can change exports. Some countries have special income; OPEC members earn a configured oil-price bonus from refinery levels.
- Refineries create oil. Steel and aluminum production require enough oil to cover combined energy consumption; if there is not enough, neither produces for that turn.
- Aviation Academy levels train pilots. Bank level 4 pays interest while at peace. Permanent modifiers can alter income, resources, personnel, pilots, production, and satisfaction.
- Bank loans add $100M and schedule two $50M deductions on subsequent turns. This is a no-interest game mechanic, not a real financial service.
- Weekly equipment upkeep is a separate admin action that subtracts oil down to zero.
- The country turn preview runs the same calculation inside a transaction and rolls it back. It is a sample because the real turn draws tax again and may run after other game changes.

## Administrator menu

| Section | Options |
| --- | --- |
| Game Control (`am_game`) | Generate and list one-time country codes; approve all-country yield; approve weekly upkeep; toggle player access; set OPEC oil price; add custom shop items and toggle them by country; inspect Undo history. |
| Countries (`am_countries`) | Select a country; view sheet; set or adjust money, oil, steel, aluminum, tax/export income, satisfaction; toggle sanctions/war; edit president; change personnel, pilot, and equipment counts; score; preview yield; set permanent percentage modifiers; edit info; set building levels and caps; change eligible faction; create a custom production building; inspect/delete roleplay entries; set parliament state; reset country or detach its player. |
| Events (`am_events`) | Upload and review Telegram video file IDs for announcement keys; toggle statement blacklist; inspect army logs and individual event entries. |
| Economy (`am_econ`) | Score categories, leaderboard with breakdown, latest trades, filtered event logs, and keyword search. |
| Security (`am_sec`) | Country reset, player kick, and game-wide wipe with typed confirmations. |
| Undo (`undo_menu`) | Shows the current admin's latest stored changes. Rollback requires a second tap and checks the same admin ID. Turn undo restores all state fields, pilots, and personnel captured in its snapshot. Other edits have specific inverse operations. |

The custom shop form accepts `name | scope | category | money | steel | aluminum | batch | weekly fuel | shot cost | description`. Scope is a country or a faction's generic catalog. New items start inactive; each eligible country can be activated separately. The form does not add new countries or new unit categories.

### Data lifecycle

- Ordinary play adds users, registration codes, resources, units, trades, roles, announcements, logs, and admin Undo entries to the local runtime SQLite file.
- Generating a replacement code invalidates unused codes for that country and detaches its previous commander. The old user's row remains.
- New registration codes contain 16 randomly selected letters and digits after `RD-`. A blocked account cannot consume a code or clear its blocked status by registering again. Existing shorter codes in a private migrated database remain readable until replaced.
- `RESET_CONFIRM` resets one country's mutable resources, buildings, units, pilots, personnel, scores, modifiers, and submitted roles. It closes that country's active market listings and pending trades. It does not remove the country row.
- `KICK_CONFIRM` detaches a player from a country without deleting the user row.
- `WIPE_ALL` clears runtime game tables, removes non-admin user rows, reseeds the country template, and restores the default oil price and active state. Admin rows are retained in `users`; their country assignments are cleared. This operation is destructive and should follow a backup.
- The event-log and roleplay screens include explicit individual delete actions. Thus it would be inaccurate to claim that only the three reset commands can delete data.
- No `/purge` command is present in the provided source. No automatic orphan-user purge is run.

### Localization status

`/language` persists each user's `fa` or `en` choice. Start and registration, top-level player/admin menus, country sheets, barracks, help articles, player construction, strike, deployment, statement, roleplay, trade and market screens, bank-loan responses, game-turn controls, building yields and level edits, faction and building-cap selection, custom-production steps, score editing, parliament state editing, media and log management, Undo controls, reset/kick confirmations, and country resource, sanction, war, president, personnel, pilot, equipment, and information edits now have English and Persian paths. The 32 country display names have English equivalents while database keys stay in Persian. Several older nested prompts and admin edit forms still use Persian text. The core database returns Persian success/error strings in some operations. This release should not be advertised as a fully translated English UI until every nested handler and notification has been migrated to the locale catalog and exercised end to end.

## Telegram behavior

Private chats support all player flows. Groups use inline keyboards, and callback actions use the clicking account's ID. Codes and secret troop manifests must be entered in private chat. Announcements go to channels configured by the host; without a destination, gameplay continues and no channel post is attempted. The bot's channel posting rights are granted on Telegram by that channel's administrator.

The bot uses polling, so the host initiates outbound Bot API requests. Telegram does not need to connect inbound to the VPS. This is why a Linux server needs no public webhook port. A server whose outbound Telegram route is filtered needs a trusted external proxy; see [deployment](DEPLOYMENT.md).
