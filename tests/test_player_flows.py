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
