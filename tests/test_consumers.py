import pytest

from channels_extensions import consumers
from channels_extensions.contrib import orjson


class TestConsumers:
    @pytest.mark.parametrize("name", ["JsonWebsocketConsumer", "AsyncJsonWebsocketConsumer"])
    def test_getattr_deprecated_alias(self, name: str) -> None:
        with pytest.deprecated_call(match=rf"channels_extensions\.contrib\.orjson\.{name}"):
            result = getattr(consumers, name)

        assert result is getattr(orjson, name)

    def test_getattr_unknown(self) -> None:
        with pytest.raises(AttributeError):
            _ = consumers.Unknown  # type: ignore[attr-defined]
