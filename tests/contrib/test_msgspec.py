import uuid

import pytest
from django.utils.translation import gettext_lazy

from channels_extensions.contrib.msgspec import AsyncJsonWebsocketConsumer, JsonWebsocketConsumer


class TestJsonWebsocketConsumer:
    def test_decode_json(self) -> None:
        payload = '{"type":"message","text":"hello"}'

        result = JsonWebsocketConsumer.decode_json(payload)

        assert result == {"type": "message", "text": "hello"}

    def test_encode_json(self) -> None:
        payload = {"type": "message", "text": "hello"}

        result = JsonWebsocketConsumer.encode_json(payload)

        assert isinstance(result, str)
        assert result == '{"type":"message","text":"hello"}'

    def test_encode_json_uuid(self) -> None:
        value = uuid.UUID("12345678-1234-5678-1234-567812345678")

        result = JsonWebsocketConsumer.encode_json({"id": value})

        assert result == '{"id":"12345678-1234-5678-1234-567812345678"}'

    def test_encode_json_uses_django_enc_hook(self) -> None:
        result = JsonWebsocketConsumer.encode_json({"text": gettext_lazy("hello")})

        assert result == '{"text":"hello"}'

    def test_encode_json_unsupported(self) -> None:
        with pytest.raises(TypeError):
            JsonWebsocketConsumer.encode_json({"value": object()})


@pytest.mark.asyncio
class TestAsyncJsonWebsocketConsumer:
    async def test_decode_json(self) -> None:
        payload = '{"type":"message","text":"hello"}'

        result = await AsyncJsonWebsocketConsumer.decode_json(payload)

        assert result == {"type": "message", "text": "hello"}

    async def test_encode_json(self) -> None:
        payload = {"type": "message", "text": "hello"}

        result = await AsyncJsonWebsocketConsumer.encode_json(payload)

        assert isinstance(result, str)
        assert result == '{"type":"message","text":"hello"}'

    async def test_encode_json_uuid(self) -> None:
        value = uuid.UUID("12345678-1234-5678-1234-567812345678")

        result = await AsyncJsonWebsocketConsumer.encode_json({"id": value})

        assert result == '{"id":"12345678-1234-5678-1234-567812345678"}'

    async def test_encode_json_uses_django_enc_hook(self) -> None:
        result = await AsyncJsonWebsocketConsumer.encode_json({"text": gettext_lazy("hello")})

        assert result == '{"text":"hello"}'

    async def test_encode_json_unsupported(self) -> None:
        with pytest.raises(TypeError):
            await AsyncJsonWebsocketConsumer.encode_json({"value": object()})
