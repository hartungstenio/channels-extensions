from collections.abc import Iterator
from typing import Any
from unittest import mock

import pytest
from asgiref.sync import SyncToAsync, async_to_sync, sync_to_async
from django.db import connections

from channels_extensions.middleware import ThreadSensitiveMiddleware


@pytest.fixture
def mock_connections() -> Iterator[mock.MagicMock]:
    with mock.patch("channels_extensions.middleware.connections") as mocked:
        yield mocked


class TestThreadSensitiveMiddleware:
    def test_call_inner_application(self, scope: dict[str, Any]) -> None:
        receive = mock.AsyncMock()
        send = mock.AsyncMock()
        inner = mock.AsyncMock()

        async_to_sync(ThreadSensitiveMiddleware(inner))(scope, receive, send)

        inner.assert_awaited_once_with(scope, receive, send)

    def test_call_distinct_context_per_call(self, scope: dict[str, Any]) -> None:
        calls = range(3)
        contexts: list[object] = []

        async def inner(scope: dict[str, Any], receive: object, send: object) -> None:  # noqa: ARG001
            contexts.append(SyncToAsync.thread_sensitive_context.get())

        middleware = ThreadSensitiveMiddleware(inner)
        for _ in calls:
            async_to_sync(middleware)(scope, mock.AsyncMock(), mock.AsyncMock())

        assert None not in contexts
        assert len({id(context) for context in contexts}) == len(calls)

    def test_call_context_cleared_afterwards(self, scope: dict[str, Any]) -> None:
        async def run() -> object:
            await ThreadSensitiveMiddleware(mock.AsyncMock())(scope, mock.AsyncMock(), mock.AsyncMock())
            return SyncToAsync.thread_sensitive_context.get(None)

        assert async_to_sync(run)() is None

    def test_call_closes_connections(self, scope: dict[str, Any], mock_connections: mock.MagicMock) -> None:
        async_to_sync(ThreadSensitiveMiddleware(mock.AsyncMock()))(scope, mock.AsyncMock(), mock.AsyncMock())

        mock_connections.close_all.assert_called_once_with()

    def test_call_closes_connections_when_inner_raises(
        self, scope: dict[str, Any], mock_connections: mock.MagicMock
    ) -> None:
        inner = mock.AsyncMock(side_effect=RuntimeError("boom"))

        with pytest.raises(RuntimeError, match="boom"):
            async_to_sync(ThreadSensitiveMiddleware(inner))(scope, mock.AsyncMock(), mock.AsyncMock())

        mock_connections.close_all.assert_called_once_with()

    @pytest.mark.django_db(transaction=True)
    def test_call_closes_persistent_connections(self, scope: dict[str, Any]) -> None:
        closes: list[mock.Mock] = []

        def connect() -> None:
            connection = connections["default"]
            connection.ensure_connection()
            connection.close_at = None  # As with CONN_MAX_AGE = None: never obsolete.
            # The in-memory SQLite test database ignores close(), so check that it is called.
            close = mock.Mock(wraps=connection.close)
            connection.close = close  # type: ignore[method-assign]
            closes.append(close)

        async def inner(scope: dict[str, Any], receive: object, send: object) -> None:  # noqa: ARG001
            await sync_to_async(connect)()

        async_to_sync(ThreadSensitiveMiddleware(inner))(scope, mock.AsyncMock(), mock.AsyncMock())

        assert len(closes) == 1
        closes[0].assert_called_once_with()
