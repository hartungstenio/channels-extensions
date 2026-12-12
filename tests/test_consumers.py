import pytest

from channels_extensions import consumers
from channels_extensions.contrib import orjson


class TestJsonWebsocketConsumer:
    def test_init_deprecated(self) -> None:
        with pytest.deprecated_call(match=r"channels_extensions\.contrib\.orjson\.JsonWebsocketConsumer"):
            consumer = consumers.JsonWebsocketConsumer()

        assert isinstance(consumer, orjson.JsonWebsocketConsumer)

    def test_init_subclass_deprecated(self) -> None:
        with pytest.deprecated_call(match=r"channels_extensions\.contrib\.orjson\.JsonWebsocketConsumer"):

            class Consumer(consumers.JsonWebsocketConsumer):
                pass

        assert issubclass(Consumer, orjson.JsonWebsocketConsumer)


class TestAsyncJsonWebsocketConsumer:
    def test_init_deprecated(self) -> None:
        with pytest.deprecated_call(match=r"channels_extensions\.contrib\.orjson\.AsyncJsonWebsocketConsumer"):
            consumer = consumers.AsyncJsonWebsocketConsumer()

        assert isinstance(consumer, orjson.AsyncJsonWebsocketConsumer)

    def test_init_subclass_deprecated(self) -> None:
        with pytest.deprecated_call(match=r"channels_extensions\.contrib\.orjson\.AsyncJsonWebsocketConsumer"):

            class Consumer(consumers.AsyncJsonWebsocketConsumer):
                pass

        assert issubclass(Consumer, orjson.AsyncJsonWebsocketConsumer)
