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
