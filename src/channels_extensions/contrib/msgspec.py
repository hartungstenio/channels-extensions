"""WebSocket consumers backed by ``msgspec``."""

from __future__ import annotations

# Python 3.15+: defer importing the optional ``msgspec`` extra until first use.
__lazy_modules__ = ["msgspec", "msgspec.json", "django_msgspec"]

from typing import Any

import msgspec.json
from channels.generic import websocket
from django_msgspec import enc_hook

from channels_extensions._compat import override


class JsonWebsocketConsumer(websocket.JsonWebsocketConsumer):
    """Synchronous JSON WebSocket consumer that encodes and decodes with ``msgspec``."""

    @override
    @classmethod
    def decode_json(cls, text_data: str) -> Any:
        return msgspec.json.decode(text_data)

    @override
    @classmethod
    def encode_json(cls, content: Any) -> str:
        return msgspec.json.encode(content, enc_hook=enc_hook).decode()


class AsyncJsonWebsocketConsumer(websocket.AsyncJsonWebsocketConsumer):
    """Asynchronous JSON WebSocket consumer that encodes and decodes with ``msgspec``."""

    @override
    @classmethod
    async def decode_json(cls, text_data: str) -> Any:
        return msgspec.json.decode(text_data)

    @override
    @classmethod
    async def encode_json(cls, content: Any) -> str:
        return msgspec.json.encode(content, enc_hook=enc_hook).decode()
