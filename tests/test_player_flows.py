from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

import main


def callback(data: str):
    return SimpleNamespace(
        data=data,
        from_user=SimpleNamespace(id=123),
        message=SimpleNamespace(answer=AsyncMock()),
        answer=AsyncMock(),
    )


@pytest.mark.asyncio
async def test_custom_munition_appears_in_strike_menu(monkeypatch):
    monkeypatch.setattr(main, "mycountry", AsyncMock(return_value="ایران"))
    monkeypatch.setattr(main, "language_of", AsyncMock(return_value="en"))
    monkeypatch.setattr(main, "cans", AsyncMock())
    monkeypatch.setattr(main.db, "get_units_dict", AsyncMock(return_value={"Custom Missile": 3}))
    monkeypatch.setattr(main.db, "units_map", AsyncMock(return_value={"Custom Missile": {"cat": "m", "shot_cost": 5}}))
    state = SimpleNamespace(update_data=AsyncMock())
    cb = callback("ms_عراق")
    await main.ms_t(cb, state)
    keyboard = cb.message.answer.await_args.kwargs["reply_markup"]
    assert any(button.callback_data == "mu_Custom Missile" for row in keyboard.inline_keyboard for button in row)


@pytest.mark.asyncio
async def test_market_lists_only_owned_equipment(monkeypatch):
    monkeypatch.setattr(main, "mycountry", AsyncMock(return_value="ایران"))
    monkeypatch.setattr(main, "language_of", AsyncMock(return_value="en"))
    monkeypatch.setattr(main, "cans", AsyncMock())
    monkeypatch.setattr(main.db, "get_units_dict", AsyncMock(return_value={"Owned": 2, "Empty": 0}))
    cb = callback("sell_new")
    await main.sell_new(cb, SimpleNamespace())
    keyboard = cb.message.answer.await_args.kwargs["reply_markup"]
    values = [button.callback_data for row in keyboard.inline_keyboard for button in row]
    assert values == ["sl_Owned"]


@pytest.mark.asyncio
async def test_statement_is_saved_without_channel(monkeypatch):
    monkeypatch.setattr(main, "mycountry", AsyncMock(return_value="ایران"))
    monkeypatch.setattr(main, "language_of", AsyncMock(return_value="en"))
    monkeypatch.setattr(main.db, "bl_is", AsyncMock(return_value=False))
    monkeypatch.setattr(main.db, "get_country", AsyncMock(return_value=("ایران", "ناتو")))
    event = AsyncMock()
    monkeypatch.setattr(main.db, "log_event", event)
    monkeypatch.setattr(main, "CHANNELS", {"tweet": None})
    message = SimpleNamespace(
        from_user=SimpleNamespace(id=123, username="player", full_name="Player"),
        photo=None, video=None, caption=None, text="A statement",
        answer=AsyncMock(),
    )
    state = SimpleNamespace(clear=AsyncMock())
    await main.tweet_do(message, state)
    event.assert_awaited_once()
    assert "No statement channel" in message.answer.await_args.args[0]
    state.clear.assert_awaited_once()


@pytest.mark.asyncio
async def test_missile_activity_is_recorded_before_player_confirmation(monkeypatch):
    order = []

    async def fire(*_args):
        order.append("fire")
        return True, "fired"

    async def record_event(*_args):
        order.append("event")

    async def answer(*_args, **_kwargs):
        order.append("answer")

    monkeypatch.setattr(main, "mycountry", AsyncMock(return_value="ایران"))
    monkeypatch.setattr(main, "language_of", AsyncMock(return_value="en"))
    monkeypatch.setattr(main.db, "fire_missiles", fire)
    monkeypatch.setattr(main.db, "log_event", record_event)
    monkeypatch.setattr(main.db, "barracks", AsyncMock(return_value="barracks"))
    monkeypatch.setattr(main, "later", lambda coroutine: coroutine.close())
    message = SimpleNamespace(text="2", from_user=SimpleNamespace(id=123), answer=answer)
    state = SimpleNamespace(get_data=AsyncMock(return_value={"unit": "Shahab-3", "target": "عراق", "point": "test"}), clear=AsyncMock())
    await main.mc_do(message, state)
    assert order == ["fire", "event", "answer"]


@pytest.mark.asyncio
async def test_unknown_building_callback_does_not_reach_upgrade(monkeypatch):
    monkeypatch.setattr(main, "mycountry", AsyncMock(return_value="ایران"))
    upgrade = AsyncMock()
    monkeypatch.setattr(main.db, "upgrade", upgrade)
    cb = callback("up_unknown")
    await main.up_do(cb)
    upgrade.assert_not_awaited()
    cb.answer.assert_awaited_once()
