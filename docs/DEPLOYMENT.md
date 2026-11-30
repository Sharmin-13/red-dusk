# Linux deployment and filtered-network setup

1. Install Python 3.10–3.14 and Git. Clone the repository under a dedicated unprivileged user. Create `.venv` and install `requirements.txt`.
2. Copy `.env.example` to `.env`; set `BOT_TOKEN` to a **new** token from BotFather and `INITIAL_ADMIN_IDS` to your numeric Telegram ID. Use `chmod 600 .env`. Keep the live database path outside any publicly served directory.
   Keep `ADMIN_BOOTSTRAP_CODE` empty when using `INITIAL_ADMIN_IDS`. Treat country registration codes as private invitations and share them directly with their intended players.
3. Use `CONNECTION_MODE=direct` if the VPS can reach `https://api.telegram.org` itself. Use `CONNECTION_MODE=proxy` with a trusted `TELEGRAM_PROXY_URL` if it cannot. `auto` tries direct and then the configured proxy. Test from that same VPS; a browser on your laptop does not establish VPS reachability.
4. If you want channel announcements, set `CHANNEL_MAIN`, `CHANNEL_NEWS`, and `CHANNEL_TWEET` and grant the bot posting permission in each channel. Leave a value empty to disable that channel output.
5. Run `python main.py` in the foreground first. Confirm the bot identity appears in the logs, `/start` responds in private, registration works with a generated code, and a test announcement reaches a channel. Then enable the systemd unit.

An example unit is provided at [`deploy/reddusk.service`](../deploy/reddusk.service). Replace the sample user and directory with your installation's absolute path. The service uses `Restart=on-failure` and starts only one polling process. Avoid running a second copy with the same token: competing pollers can interrupt `getUpdates` delivery.

```bash
sudo cp deploy/reddusk.service /etc/systemd/system/reddusk.service
sudo systemctl daemon-reload
sudo systemctl enable --now reddusk.service
sudo systemctl status reddusk.service
journalctl -u reddusk.service -f
```

The bot uses long polling. You do not need an inbound webhook, public web port, domain, TLS certificate, or reverse proxy for the bot. You do need outbound access to the Bot API directly or through the configured proxy. The old backup's Cloudflare Worker URL is deliberately absent. A generic worker that forwards a URL carrying `bot<TOKEN>` can expose that token in access logs and must not be assumed safe.

For backups, stop the service or use SQLite's online backup API, and store the copy privately. Do not commit a live `.sqlite3`, `-wal`, or `-shm` file. The included seed database is not a backup of campaign progress. To upgrade, back up first, pull a tagged revision, install dependencies, run the tests, and restart the service. A schema migration should be rehearsed against a private copy of the live database.
