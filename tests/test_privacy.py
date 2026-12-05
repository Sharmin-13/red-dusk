from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

import main


@pytest.mark.asyncio
async def test_registration_codes_cannot_be_generated_from_group(monkeypatch):
    monkeypatch.setattr(main.db, "is_admin", AsyncMock(return_value=True))
    callback = SimpleNamespace(
        data="gc_ایران",
        from_user=SimpleNamespace(id=123),
        message=SimpleNamespace(chat=SimpleNamespace(type="supergroup")),
        answer=AsyncMock(),
    )
    handler = AsyncMock()
    await main.admin_guard(
        handler,
        SimpleNamespace(callback_query=callback, message=None),
        {},
    )
    handler.assert_not_awaited()
    callback.answer.assert_awaited_once()
    assert callback.answer.await_args.kwargs["show_alert"] is True


@pytest.mark.asyncio
async def test_registration_codes_still_work_in_private(monkeypatch):
    monkeypatch.setattr(main.db, "is_admin", AsyncMock(return_value=True))
    callback = SimpleNamespace(
        data="gc_ایران",
        from_user=SimpleNamespace(id=123),
        message=SimpleNamespace(chat=SimpleNamespace(type="private")),
        answer=AsyncMock(),
    )
    handler = AsyncMock()
    await main.admin_guard(
        handler,
        SimpleNamespace(callback_query=callback, message=None),
        {},
    )
    handler.assert_awaited_once()


@pytest.mark.asyncio
async def test_building_menu_exposes_engineering_school(monkeypatch):
    monkeypatch.setattr(main, "mycountry", AsyncMock(return_value="ایران"))
    monkeypatch.setattr(main, "language_of", AsyncMock(return_value="en"))
    monkeypatch.setattr(main, "delmsg", AsyncMock())
    monkeypatch.setattr(main, "cans", AsyncMock())
    monkeypatch.setattr(main.db, "get_builds", AsyncMock(return_value={}))
    country = ["ایران", "", "", 5, 5, 5]
    monkeypatch.setattr(main.db, "get_country", AsyncMock(return_value=country))
    message = SimpleNamespace(answer=AsyncMock())
    callback = SimpleNamespace(from_user=SimpleNamespace(id=123), message=message)
    await main.bm_b(callback)
    keyboard = message.answer.await_args.kwargs["reply_markup"]
    assert "Engineering School" in message.answer.await_args.args[0]
    assert any(button.callback_data == "up_engineer" for row in keyboard.inline_keyboard for button in row)


@pytest.mark.asyncio
async def test_admin_building_levels_include_engineering_school(monkeypatch):
    monkeypatch.setattr(main, "delmsg", AsyncMock())
    monkeypatch.setattr(main, "cans", AsyncMock())
    monkeypatch.setattr(main, "language_of", AsyncMock(return_value="en"))
    monkeypatch.setattr(main.db, "get_builds", AsyncMock(return_value={}))
    monkeypatch.setattr(main.db, "get_country", AsyncMock(return_value=["ایران", "", "", 5, 5, 5]))
    monkeypatch.setattr(main.db, "get_custom_builds", AsyncMock(return_value=[]))
    message = SimpleNamespace(answer=AsyncMock())
    callback = SimpleNamespace(data="blv_ایران", message=message)
    await main.blv_t(callback)
    keyboard = message.answer.await_args.kwargs["reply_markup"]
    assert any(button.callback_data == "blvb_ایران_engineer" for row in keyboard.inline_keyboard for button in row)
