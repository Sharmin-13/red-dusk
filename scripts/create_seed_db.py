"""Build the privacy-safe RED DUSK seed database from source constants."""

from __future__ import annotations

import argparse
import asyncio
from pathlib import Path

import aiosqlite

import db

EMPTY_RUNTIME_TABLES = (
    "access_codes",
    "c_units",
    "c_pilots",
    "c_personnel",
    "custom_builds",
    "custom_units",
    "event_logs",
    "market",
    "media_assets",
    "modifs",
    "roles",
    "score_entries",
    "scores",
    "shop_country_items",
    "trades",
    "tweet_blacklist",
    "undo_log",
    "users",
    "war_events",
)


def prepare_output(output: Path, *, force: bool) -> Path:
    output = output.resolve()
    if output.exists() and not force:
        raise FileExistsError(f"{output} exists; pass --force to replace it")
    if output.exists():
        output.unlink()
    output.parent.mkdir(parents=True, exist_ok=True)
    return output


async def build(output: Path) -> None:
    db.set_database_path(output)
    await db.init_db()
    async with aiosqlite.connect(output) as connection:
        for table in EMPTY_RUNTIME_TABLES:
            async with connection.execute(f"SELECT COUNT(*) FROM {table}") as cursor:
                count = (await cursor.fetchone())[0]
            if count:
                raise RuntimeError(f"privacy check failed: {table} contains {count} rows")
        async with connection.execute("SELECT COUNT(*) FROM countries") as cursor:
            if (await cursor.fetchone())[0] != 32:
                raise RuntimeError("seed must contain exactly 32 countries")
        async with connection.execute("PRAGMA integrity_check") as cursor:
            if (await cursor.fetchone())[0] != "ok":
                raise RuntimeError("SQLite integrity check failed")
        async with connection.execute("PRAGMA journal_mode=DELETE"):
            pass
        await connection.commit()
        await connection.execute("VACUUM")
        await connection.commit()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/reddusk.seed.sqlite3"),
    )
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    output = prepare_output(args.output, force=args.force)
    asyncio.run(build(output))
    print(output)


if __name__ == "__main__":
    main()
