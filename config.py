"""Environment-only configuration for RED DUSK.

No credential, Telegram ID, channel, proxy, or deployment-specific URL belongs
in source control. Copy ``.env.example`` to ``.env`` for local development.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


def _csv_ints(value: str | None) -> frozenset[int]:
    if not value:
        return frozenset()
    try:
        return frozenset(int(item.strip()) for item in value.split(",") if item.strip())
    except ValueError as exc:
        raise ValueError("INITIAL_ADMIN_IDS must contain comma-separated integers") from exc


def _optional(value: str | None) -> str | None:
    value = (value or "").strip()
    return value or None


@dataclass(frozen=True, slots=True)
class Settings:
    bot_token: str
    initial_admin_ids: frozenset[int]
    admin_bootstrap_code: str | None
    channels: dict[str, str | None]
    connection_mode: str
    telegram_proxy_url: str | None
    database_path: Path
    log_level: str
    log_file: Path
    default_language: str


def load_settings(*, require_token: bool = True) -> Settings:
    token = (os.getenv("BOT_TOKEN") or "").strip()
    if require_token and not token:
        raise RuntimeError("BOT_TOKEN is required; copy .env.example to .env")

    mode = (os.getenv("CONNECTION_MODE") or "auto").strip().lower()
    if mode not in {"auto", "direct", "proxy"}:
        raise ValueError("CONNECTION_MODE must be auto, direct, or proxy")

    proxy = _optional(os.getenv("TELEGRAM_PROXY_URL"))
    if mode == "proxy" and not proxy:
        raise ValueError("TELEGRAM_PROXY_URL is required in proxy mode")
    if proxy and not proxy.startswith(("socks5://", "socks4://", "http://", "https://")):
        raise ValueError("TELEGRAM_PROXY_URL must use socks5, socks4, http, or https")

    language = (os.getenv("DEFAULT_LANGUAGE") or "fa").strip().lower()
    if language not in {"fa", "en"}:
        raise ValueError("DEFAULT_LANGUAGE must be fa or en")

    return Settings(
        bot_token=token,
        initial_admin_ids=_csv_ints(os.getenv("INITIAL_ADMIN_IDS")),
        admin_bootstrap_code=_optional(os.getenv("ADMIN_BOOTSTRAP_CODE")),
        channels={
            "main": _optional(os.getenv("CHANNEL_MAIN")),
            "tweet": _optional(os.getenv("CHANNEL_TWEET")),
            "news": _optional(os.getenv("CHANNEL_NEWS")),
        },
        connection_mode=mode,
        telegram_proxy_url=proxy,
        database_path=Path(os.getenv("DATABASE_PATH") or "data/reddusk.sqlite3"),
        log_level=(os.getenv("LOG_LEVEL") or "INFO").upper(),
        log_file=Path(os.getenv("LOG_FILE") or "logs/reddusk.log"),
        default_language=language,
    )


# Backward-compatible names used by the original two-file engine.
_SETTINGS = load_settings(require_token=False)
BOT_TOKEN = _SETTINGS.bot_token
ADMIN_CODE = _SETTINGS.admin_bootstrap_code
BOT_PROXY = _SETTINGS.telegram_proxy_url
CHANNELS = _SETTINGS.channels
DATABASE_PATH = _SETTINGS.database_path
INITIAL_ADMIN_IDS = _SETTINGS.initial_admin_ids
CONNECTION_MODE = _SETTINGS.connection_mode
DEFAULT_LANGUAGE = _SETTINGS.default_language
LOG_LEVEL = _SETTINGS.log_level
LOG_FILE = _SETTINGS.log_file
