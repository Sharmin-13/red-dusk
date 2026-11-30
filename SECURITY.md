# Security policy

## Supported version

Security fixes target the latest `main` branch and current release. Older campaign deployments should update after backing up their private database.

## Report privately

Do not post a working exploit, Telegram token, proxy credential, live database, or player information in a public issue. Contact [@shaplier](https://t.me/shaplier) privately with the affected version, reproduction steps using synthetic data, impact, and a suggested mitigation if you have one. A maintainer will acknowledge the report and coordinate a fix before public disclosure.

## Host operator checklist

- Create a new BotFather token. Rotate any token that appeared in an old backup, log, or message.
- Rotate the paid proxy credential that was embedded in the supplied historical configuration. A new repository cannot invalidate that old password.
- Put tokens and proxy credentials in a local `.env` with permissions restricted to the bot's service account; never include them in Git or a support ticket.
- Configure administrators through `INITIAL_ADMIN_IDS`. Leave the shared bootstrap code empty unless you specifically need it, and never send it in a group.
- Keep a private backup of the live SQLite file before major admin changes. Run one polling process per bot token.
- Grant the bot only the Telegram group/channel permissions it needs. Do not put private military manifests or registration codes in groups.

## Scope and known constraints

The game uses Telegram accounts for identity; it does not implement independent password login or end-to-end encrypted game records. Group messages and channel announcements follow Telegram's visibility rules. Admin Undo is scoped by Telegram user ID, but older changes can conflict with newer activity. Operational errors may prevent a channel announcement after a game state change; review logs and manually retry the announcement if needed.
