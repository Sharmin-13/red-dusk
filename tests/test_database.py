from __future__ import annotations

import asyncio

import aiosqlite
import pytest

import db


@pytest.fixture
async def database(tmp_path):
    path = tmp_path / "test.sqlite3"
    db.set_database_path(path)
    await db.init_db()
    return path


async def scalar(path, sql, params=()):
    async with aiosqlite.connect(path) as connection:
        cursor = await connection.execute(sql, params)
        row = await cursor.fetchone()
        return row[0]


@pytest.mark.asyncio
async def test_fresh_database_contains_only_seed_game_state(database):
    assert await scalar(database, "SELECT COUNT(*) FROM countries") == 32
    assert await scalar(database, "SELECT COUNT(*) FROM c_state") == 32
    assert await scalar(database, "SELECT COUNT(*) FROM c_build") == 32 * 6
    assert await scalar(database, "SELECT COUNT(*) FROM users") == len(db.INITIAL_ADMIN_IDS)
    for table in (
        "access_codes", "c_units", "c_pilots", "c_personnel", "event_logs",
        "market", "media_assets", "roles", "score_entries", "scores", "trades",
        "undo_log", "war_events",
    ):
        assert await scalar(database, f"SELECT COUNT(*) FROM {table}") == 0


def test_every_country_has_an_english_display_name():
    assert {country[0] for country in db.COUNTRIES} == set(db.COUNTRY_NAMES_EN)
    assert db.country_label("ایران", "en") == "Iran"
    assert db.country_label("ایران", "fa") == "ایران"


@pytest.mark.asyncio
async def test_registration_code_is_single_use_and_replaces_previous_code(database):
    country = "ایران"
    first = await db.gen_code(country)
    second = await db.gen_code(country)
    assert first != second
    assert len(first) == 19 and first.startswith("RD-")
    assert await db.register(1001, first) is None
    assert await db.register(1001, second) == country
    assert await db.register(1002, second) is None

    third = await db.gen_code(country)
    assert (await db.get_user(1001))[1] is None
    assert await db.register(1002, third) == country
    assert (await db.get_user(1002))[1] == country


@pytest.mark.asyncio
async def test_blocked_user_cannot_consume_code_or_rejoin(database):
    country = "ایران"
    code = await db.gen_code(country)
    async with aiosqlite.connect(database) as connection:
        await connection.execute(
            "INSERT INTO users (tg_id, blocked) VALUES (?, 1)", (3001,)
        )
        await connection.commit()
    assert await db.register(3001, code) == "BLOCKED"
    assert await scalar(database, "SELECT is_used FROM access_codes WHERE code=?", (code,)) == 0
    assert await db.register(3002, code) == country
    assert (await db.get_user(3001))[5] == 1


@pytest.mark.asyncio
async def test_barracks_escapes_equipment_names_for_telegram_html(database):
    await db.set_units("ایران", "R&D <prototype>", 2)
    for language in ("fa", "en"):
        message = await db.barracks("ایران", language)
        assert "R&amp;D &lt;prototype&gt;" in message
        assert "R&D <prototype>" not in message


@pytest.mark.asyncio
async def test_missile_debit_and_war_record_are_atomic(database):
    await db.set_units("ایران", "Shahab-3", 3)
    money_before = (await db.get_state("ایران"))[0]
    ok, _ = await db.fire_missiles("ایران", "Shahab-3", 1, "عراق", "test point")
    assert ok
    assert await db.get_unit_qty("ایران", "Shahab-3") == 2
    assert (await db.get_state("ایران"))[0] < money_before
    assert await scalar(database, "SELECT COUNT(*) FROM war_events WHERE etype='missile'") == 1
    assert await scalar(database, "SELECT COUNT(*) FROM event_logs WHERE etype='missile'") == 1

    async with aiosqlite.connect(database) as connection:
        await connection.execute(
            "CREATE TRIGGER fail_missile_log BEFORE INSERT ON war_events BEGIN SELECT RAISE(ABORT, 'log failed'); END"
        )
        await connection.commit()
    balance = (await db.get_state("ایران"))[0]
    with pytest.raises(aiosqlite.IntegrityError):
        await db.fire_missiles("ایران", "Shahab-3", 1, "عراق", "second point")
    assert await db.get_unit_qty("ایران", "Shahab-3") == 2
    assert (await db.get_state("ایران"))[0] == balance


@pytest.mark.asyncio
async def test_missile_feedback_is_available_in_english(database):
    await db.set_units("ایران", "Shahab-3", 2)
    ok, feedback = await db.fire_missiles("ایران", "Shahab-3", 1, "عراق", "test", "en")
    assert ok
    assert "Fired 1" in feedback
    assert "Shot cost" in feedback


@pytest.mark.asyncio
async def test_march_records_commit_together(database):
    await db.record_march("ایران", "land", "Tehran", "Baghdad", "18:00", "2 battalions")
    assert await scalar(database, "SELECT COUNT(*) FROM war_events WHERE etype='march_land'") == 1
    assert await scalar(database, "SELECT COUNT(*) FROM event_logs WHERE etype='march'") == 1
    assert await scalar(database, "SELECT COUNT(*) FROM event_logs WHERE etype='army'") == 1


@pytest.mark.asyncio
async def test_building_yield_descriptions_have_english_variants(database):
    assert "barrels of oil" in await db.building_yield_desc("ایران", "refinery", 2, "en")
    assert "engineers" in await db.building_yield_desc("ایران", "engineer", 2, "en")
    assert "pilot" in await db.building_yield_desc("ایران", "aviation", 2, "en")


@pytest.mark.asyncio
async def test_turn_preview_matches_engine_without_mutating_game(database, monkeypatch):
    monkeypatch.setattr(db.random, "uniform", lambda low, high: low)
    await db.set_building_level("ایران", "refinery", 2)
    await db.set_building_level("ایران", "steel", 1)
    await db.set_modif("ایران", "tax_income", 15)
    before = await db.snapshot_yield_state()
    preview = await db.preview_yield("ایران", "en")
    assert await db.snapshot_yield_state() == before
    assert "Turn preview — Iran" in preview
    actual = await db.apply_yield("ایران")
    for delta in actual:
        assert f"({delta:+,.0f})" in preview


@pytest.mark.asyncio
async def test_faction_change_rejects_unknown_country_and_side(database):
    assert (await db.change_side("unknown", "ناتو"))[0] is False
    assert (await db.change_side("عراق", "unknown"))[0] is False


@pytest.mark.asyncio
async def test_custom_building_rejects_invalid_economic_values(database):
    with pytest.raises(ValueError):
        await db.add_custom_build("ایران", "Invalid", "money", -5, 0, 0, 5)
    with pytest.raises(ValueError):
        await db.add_custom_build("ایران", "Invalid", "money", 5, float("inf"), 0, 5)
    with pytest.raises(ValueError):
        await db.add_custom_build("ایران", "Invalid", "money", 5, 0, 0, 0)
    assert await scalar(database, "SELECT COUNT(*) FROM custom_builds") == 0


@pytest.mark.asyncio
async def test_country_reset_closes_open_offers(database):
    await db.set_units("ایران", "Shahab-3", 3)
    assert await db.add_listing("ایران", "Shahab-3", 1, 1000)
    trade = await db.create_trade("ایران", "عراق", "oil", 100, "money", 1000)
    await db.reset_country("ایران")
    assert await db.list_market() == []
    assert await db.pending_trades("ایران") == []
    assert await scalar(database, "SELECT status FROM trades WHERE id=?", (trade,)) == "cancelled"
    assert await db.get_unit_qty("ایران", "Shahab-3") == 0


@pytest.mark.asyncio
async def test_game_wipe_keeps_only_admins_and_restores_settings(database):
    async with aiosqlite.connect(database) as connection:
        await connection.execute("INSERT INTO users (tg_id, is_admin, country) VALUES (9001, 1, 'ایران')")
        await connection.execute("INSERT INTO users (tg_id, country) VALUES (9002, 'عراق')")
        await connection.commit()
    await db.set_setting("bot_active", "0")
    await db.set_oil_price(250)
    await db.wipe_all()
    assert await scalar(database, "SELECT COUNT(*) FROM users WHERE is_admin=0") == 0
    assert await scalar(database, "SELECT country FROM users WHERE tg_id=9001") is None
    assert await db.get_setting("bot_active") == "1"
    assert await db.get_oil_price() == 80


@pytest.mark.asyncio
async def test_trade_settles_once_and_checks_both_balances(database):
    seller, buyer = "ایران", "عراق"
    seller_before = await db.get_state(seller)
    buyer_before = await db.get_state(buyer)
    trade_id = await db.create_trade(seller, buyer, "oil", 1000, "money", 2_000_000)

    assert (await db.confirm_trade(trade_id, seller))[0] is True
    completed, message = await db.confirm_trade(trade_id, buyer)
    assert completed is True and "جابه‌جا" in message
    assert await db.confirm_trade(trade_id, buyer) == (False, "این ترید قبلاً بسته شده است")

    seller_after = await db.get_state(seller)
    buyer_after = await db.get_state(buyer)
    assert seller_after[1] == seller_before[1] - 1000
    assert buyer_after[1] == buyer_before[1] + 1000
    assert seller_after[0] == seller_before[0] + 2_000_000
    assert buyer_after[0] == buyer_before[0] - 2_000_000

    too_large = await db.create_trade(seller, buyer, "oil", 10**12, "money", 1)
    await db.confirm_trade(too_large, seller)
    ok, _ = await db.confirm_trade(too_large, buyer)
    assert ok is False
    assert (await db.get_state(seller))[1] == seller_after[1]


@pytest.mark.asyncio
async def test_trade_rejects_invalid_or_negative_values(database):
    with pytest.raises(ValueError):
        await db.create_trade("ایران", "عراق", "money; DROP TABLE users", 1, "oil", 1)
    with pytest.raises(ValueError):
        await db.create_trade("ایران", "عراق", "money", -1, "oil", 1)


@pytest.mark.asyncio
async def test_market_rejects_negative_listing_and_sells_once(database):
    seller, buyer = "ایران", "عراق"
    await db.set_units(seller, "Shahab-3", 10)
    assert await db.add_listing(seller, "Shahab-3", -5, -10) is False
    assert await db.add_listing(seller, "Shahab-3", 5, 1_000_000) is True
    listing_id = (await db.list_market())[0][0]
    assert await db.buy(buyer, listing_id) is True
    assert await db.buy("پاکستان", listing_id) == "آگهی وجود ندارد"
    assert await db.get_unit_qty(seller, "Shahab-3") == 5
    assert await db.get_unit_qty(buyer, "Shahab-3") == 5


@pytest.mark.asyncio
async def test_concurrent_market_buy_has_one_winner(database):
    seller = "ایران"
    await db.set_units(seller, "Shahab-3", 5)
    assert await db.add_listing(seller, "Shahab-3", 5, 1) is True
    listing_id = (await db.list_market())[0][0]
    results = await asyncio.gather(
        db.buy("عراق", listing_id),
        db.buy("پاکستان", listing_id),
    )
    assert results.count(True) == 1
    quantities = await asyncio.gather(
        *(db.get_unit_qty(country, "Shahab-3") for country in ("عراق", "پاکستان"))
    )
    assert sum(quantities) == 5


@pytest.mark.asyncio
async def test_yield_snapshot_restores_every_mutated_field(database):
    country = "ایران"
    await db.set_building_level(country, "aviation", 1)
    await db.set_personnel(country, db.PERSONNEL_CATS[0], 100)
    await db.set_pilots(country, 1, 10)
    await db.set_modif(country, "pers_0", 10)
    await db.set_modif(country, "pil_1", 10)
    before = await db.snapshot_yield_state()

    result = await db.apply_yield_all()
    assert len(result) == 32
    assert await db.get_personnel(country) != before[country]["personnel"]
    await db.restore_yield_state(before)
    assert await db.snapshot_yield_state() == before


@pytest.mark.asyncio
async def test_turn_and_undo_record_commit_together(database):
    before = await db.snapshot_yield_state()
    results, undo_id = await db.apply_yield_all_with_undo(12345)
    assert len(results) == 32
    undo = await db.get_undo(undo_id)
    assert undo[1] == 12345
    assert undo[3] == "yield_batch"
    assert undo[4]["s"] == before
    assert await scalar(database, "SELECT COUNT(*) FROM event_logs WHERE etype='yield'") == 1


@pytest.mark.asyncio
async def test_missile_count_must_be_positive(database):
    await db.set_units("ایران", "Shahab-3", 5)
    before = await db.get_unit_qty("ایران", "Shahab-3")
    ok, _ = await db.fire_missiles("ایران", "Shahab-3", -2)
    assert ok is False
    assert await db.get_unit_qty("ایران", "Shahab-3") == before


@pytest.mark.asyncio
async def test_admin_economy_settings_reject_negative_values(database):
    assert await db.set_cap("ایران", "refinery", -1) is False
    with pytest.raises(ValueError):
        await db.set_oil_price(-10)
    assert await db.get_oil_price() >= 0


@pytest.mark.asyncio
async def test_custom_shop_item_requires_country_activation(database):
    country = "ایران"
    unit = "Test Rover"
    await db.add_custom_unit(
        (unit, country, 100_000, 2, 0, 0, 0, 1, 0, 0, "g", "", "Test ground vehicle", 0)
    )
    assert unit not in await db.units_map(country)
    assert await db.build_unit(country, unit) == (False, "یونیت یافت نشد")
    assert await db.set_shop_item_active(country, unit, True)
    assert unit in await db.units_map(country)
    ok, _ = await db.build_unit(country, unit)
    assert ok
    assert await db.get_unit_qty(country, unit) == 1
    assert await db.set_shop_item_active(country, unit, False)
    assert unit not in await db.units_map(country)


@pytest.mark.asyncio
async def test_custom_unit_cannot_replace_existing_name_or_use_nonfinite_cost(database):
    valid = ("Test Scout", "ایران", 100_000, 1, 0, 0, 0, 1, 0, 0, "g", "", "Scout", 0)
    await db.add_custom_unit(valid)
    with pytest.raises(aiosqlite.IntegrityError):
        await db.add_custom_unit(valid)
    with pytest.raises(ValueError):
        await db.add_custom_unit(("Unsafe", "ایران", float("inf"), 1, 0, 0, 0, 1, 0, 0, "g", "", "Scout", 0))
    assert await scalar(database, "SELECT COUNT(*) FROM custom_units") == 1


@pytest.mark.asyncio
async def test_missile_strike_uses_missile_not_air_defense(database):
    country = "ایران"
    assert "Shahab-3" in db.SHOT_COST
    assert "S-300PS" not in db.SHOT_COST
    await db.set_units(country, "Shahab-3", 2)
    money_before = (await db.get_state(country))[0]
    ok, _ = await db.fire_missiles(country, "Shahab-3", 1)
    assert ok
    assert await db.get_unit_qty(country, "Shahab-3") == 1
    assert (await db.get_state(country))[0] == money_before - db.SHOT_COST["Shahab-3"]
