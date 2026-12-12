"""Deprecated aliases of :mod:`channels_extensions.contrib.orjson`."""

from __future__ import annotations

from channels_extensions._compat import deprecated
from channels_extensions.contrib import orjson


@deprecated("Use channels_extensions.contrib.orjson.JsonWebsocketConsumer instead.")
class JsonWebsocketConsumer(orjson.JsonWebsocketConsumer):
    """Deprecated alias of :class:`channels_extensions.contrib.orjson.JsonWebsocketConsumer`."""


@deprecated("Use channels_extensions.contrib.orjson.AsyncJsonWebsocketConsumer instead.")
class AsyncJsonWebsocketConsumer(orjson.AsyncJsonWebsocketConsumer):
    """Deprecated alias of :class:`channels_extensions.contrib.orjson.AsyncJsonWebsocketConsumer`."""
