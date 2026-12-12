"""Channel layer implementations and helpers."""

from __future__ import annotations

# Python 3.15+: defer importing these modules until first use.
__lazy_modules__ = ["asyncio_extensions", "django.core.exceptions", "django.utils.crypto"]

from typing import TYPE_CHECKING, Any

from asyncio_extensions import checkpoint, sleep_forever
from channels import DEFAULT_CHANNEL_LAYER
from channels.layers import BaseChannelLayer
from channels.layers import get_channel_layer as original_get_channel_layer
from django.core.exceptions import ImproperlyConfigured
from django.utils.crypto import get_random_string

from ._compat import override

if TYPE_CHECKING:
    import re


class DummyChannelLayer(BaseChannelLayer):
    """Dummy channel layer implementation.

    This is a no-op channel layer. It never send or receive any message.
    """

    extensions = ["groups", "flush"]  # noqa: RUF012

    def __init__(
        self,
        expiry: int = 60,
        capacity: int = 100,
        channel_capacity: dict[re.Pattern[str] | str, int] | None = None,
    ) -> None:
        """Initialize the layer; arguments are forwarded to :class:`~channels.layers.BaseChannelLayer`."""
        super().__init__(expiry, capacity, channel_capacity)

    @override
    async def send(self, channel: str, message: dict[str, Any]) -> None:
        """
        Send a message onto a (general or specific) channel.

        Do nothing.
        """
        await checkpoint()

    @override
    async def receive(self, channel: str) -> dict[str, Any]:
        """
        Receive the first message that arrives on the channel.

        Never returns.
        """
        await sleep_forever()

    @override
    async def new_channel(self, prefix: str = "specific") -> str:
        """Return a new channel name that can be used as a specific channel in this process."""
        await checkpoint()
        return f"{prefix}.null!{get_random_string(12)}"

    @override
    async def flush(self) -> None:
        """Reset the channel layer to a blank state."""
        await checkpoint()

    @override
    async def group_add(self, group: str, channel: str) -> None:
        """Add a channel to the group."""
        await checkpoint()

    @override
    async def group_discard(self, group: str, channel: str) -> None:
        """Remove the channel from the group."""
        await checkpoint()

    @override
    async def group_send(self, group: str, message: dict[str, Any]) -> None:
        """Send a message to the group."""
        await checkpoint()


def get_channel_layer(alias: str = DEFAULT_CHANNEL_LAYER) -> BaseChannelLayer:
    """Return a channel layer by alias.

    This is a wrapper around :func:`channels.layers.get_channel_layer` that throws an error for
    invalid aliases.

    Returns:
        The channel layer.

    Raises:
        ImproperlyConfigured: when the alias is invalid.
    """
    channel_layer: BaseChannelLayer | None = original_get_channel_layer(alias)

    if not channel_layer:
        msg: str = f"{alias} isn't an available channel layer"
        raise ImproperlyConfigured(msg)

    return channel_layer
