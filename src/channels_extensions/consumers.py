"""Deprecated alias of :mod:`channels_extensions.contrib.orjson`."""

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from channels_extensions.contrib.orjson import AsyncJsonWebsocketConsumer, JsonWebsocketConsumer

__all__ = ["AsyncJsonWebsocketConsumer", "JsonWebsocketConsumer"]


def __getattr__(name: str) -> Any:  # noqa: ANN401
    if name in __all__:
        warnings.warn(
            f"channels_extensions.consumers.{name} is deprecated, use channels_extensions.contrib.orjson.{name}.",
            DeprecationWarning,
            stacklevel=2,
        )
        from channels_extensions.contrib import orjson  # noqa: PLC0415

        return getattr(orjson, name)
    msg = f"module {__name__!r} has no attribute {name!r}"
    raise AttributeError(msg)
