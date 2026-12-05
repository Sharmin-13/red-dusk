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
@pytest.mark.parametrize("action", ["sec_wa", "rs_ایران", "kk_ایران"])
async def test_destructive_admin_actions_require_private_chat(monkeypatch, action):
    monkeypatch.setattr(main.db, "is_admin", AsyncMock(return_value=True))
    callback = SimpleNamespace(
        data=action,
        from_user=SimpleNamespace(id=123),
        message=SimpleNamespace(chat=SimpleNamespace(type="supergroup")),
        answer=AsyncMock(),
    )
    handler = AsyncMock()
    await main.admin_guard(handler, SimpleNamespace(callback_query=callback, message=None), {})
    handler.assert_not_awaited()
    callback.answer.assert_awaited_once()


@pytest.mark.asyncio
@pytest.mark.parametrize("action", ["bk_econ", "bk_events"])
async def test_admin_back_navigation_rejects_non_admin(monkeypatch, action):
    monkeypatch.setattr(main.db, "is_admin", AsyncMock(return_value=False))
    callback = SimpleNamespace(data=action, from_user=SimpleNamespace(id=42), answer=AsyncMock())
    handler = AsyncMock()
    await main.admin_guard(handler, SimpleNamespace(callback_query=callback, message=None), {})
    handler.assert_not_awaited()
    callback.answer.assert_awaited_once()


@pytest.mark.asyncio
@pytest.mark.parametrize("action", ["dm_t", "tr_ایران", "tc_1", "buy_1"])
async def test_player_actions_require_a_country(monkeypatch, action):
    monkeypatch.setattr(main, "mycountry", AsyncMock(return_value=None))
    callback = SimpleNamespace(data=action, from_user=SimpleNamespace(id=42), answer=AsyncMock())
    handler = AsyncMock()
    await main.player_guard(handler, SimpleNamespace(callback_query=callback), {})
    handler.assert_not_awaited()
    callback.answer.assert_awaited_once()


@pytest.mark.asyncio
async def test_blocked_player_has_no_active_country(monkeypatch):
    monkeypatch.setattr(main.db, "get_user", AsyncMock(return_value=(0, "ایران", "", "", 1, 1)))
    assert await main.mycountry(42) is None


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


@pytest.mark.asyncio
async def test_wipe_confirmation_ignores_non_text_message(monkeypatch):
    wipe = AsyncMock()
    monkeypatch.setattr(main.db, "wipe_all", wipe)
    monkeypatch.setattr(main, "language_of", AsyncMock(return_value="en"))
    message = SimpleNamespace(text=None, answer=AsyncMock())
    state = SimpleNamespace(clear=AsyncMock())
    await main.wa_do(message, state)
    wipe.assert_not_awaited()
    message.answer.assert_awaited_once()


@pytest.mark.asyncio
async def test_undo_confirmation_escapes_custom_labels(monkeypatch):
    monkeypatch.setattr(main.db, "get_undo", AsyncMock(return_value=(1, 123, "R&D <test>", "info", {})))
    monkeypatch.setattr(main, "cans", AsyncMock())
    monkeypatch.setattr(main, "language_of", AsyncMock(return_value="en"))
    cb = SimpleNamespace(data="undo_1", from_user=SimpleNamespace(id=123), message=SimpleNamespace(answer=AsyncMock()))
    await main.undo_do(cb)
    text = cb.message.answer.await_args.args[0]
    assert "R&amp;D &lt;test&gt;" in text


@pytest.mark.asyncio
async def test_stale_cap_button_does_not_crash_or_change_data(monkeypatch):
    monkeypatch.setattr(main.db, "set_cap", AsyncMock())
    cb = SimpleNamespace(data="capv_10", answer=AsyncMock())
    state = SimpleNamespace(get_data=AsyncMock(return_value={}))
    await main.capv_do(cb, state)
    main.db.set_cap.assert_not_awaited()
    cb.answer.assert_awaited_once()


@pytest.mark.asyncio
async def test_typed_cap_change_creates_undo(monkeypatch):
    monkeypatch.setattr(main.db, "get_country", AsyncMock(return_value=["ایران", "", "", 5, 5, 5]))
    monkeypatch.setattr(main.db, "set_cap", AsyncMock(return_value=True))
    undo = AsyncMock(return_value=77)
    monkeypatch.setattr(main.db, "push_undo", undo)
    monkeypatch.setattr(main, "language_of", AsyncMock(return_value="en"))
    message = SimpleNamespace(text="10", from_user=SimpleNamespace(id=123), answer=AsyncMock())
    state = SimpleNamespace(get_data=AsyncMock(return_value={"cc": "ایران", "cbt": "refinery"}), clear=AsyncMock())
    await main.cap_do(message, state)
    undo.assert_awaited_once()
    assert undo.await_args.kwargs["old"] == 5
    keyboard = message.answer.await_args.kwargs["reply_markup"]
    assert keyboard.inline_keyboard[0][0].callback_data == "undo_77"


@pytest.mark.asyncio
async def test_parliament_state_is_escaped_in_html(monkeypatch):
    monkeypatch.setattr(main.db, "get_parliament_state", AsyncMock(return_value="plan <draft>"))
    monkeypatch.setattr(main.db, "get_country", AsyncMock(return_value=["ایران", "", "", 0, 0, 0, 0, 0, 0, "Council", "", ""]))
    monkeypatch.setattr(main, "language_of", AsyncMock(return_value="en"))
    monkeypatch.setattr(main, "cans", AsyncMock())
    cb = SimpleNamespace(data="pp_ایران", message=SimpleNamespace(answer=AsyncMock()))
    state = SimpleNamespace(update_data=AsyncMock())
    await main.pp_view(cb, state)
    text = cb.message.answer.await_args.args[0]
    assert "plan &lt;draft&gt;" in text


@pytest.mark.asyncio
async def test_invalid_score_category_is_rejected(monkeypatch):
    cb = SimpleNamespace(data="scc_invalid", answer=AsyncMock())
    state = SimpleNamespace(update_data=AsyncMock())
    await main.scc_t(cb, state)
    state.update_data.assert_not_awaited()
    cb.answer.assert_awaited_once()


@pytest.mark.asyncio
async def test_statement_blacklist_rejects_unknown_country(monkeypatch):
    monkeypatch.setattr(main.db, "get_country", AsyncMock(return_value=None))
    add = AsyncMock()
    monkeypatch.setattr(main.db, "bl_add", add)
    cb = SimpleNamespace(data="bl_unknown", answer=AsyncMock())
    await main.bl_do(cb)
    add.assert_not_awaited()
    cb.answer.assert_awaited_once()
