---
name: channels-extensions
description: Official channels-extensions usage guidance. Use when integrating or troubleshooting channels-extensions in a Django Channels project, including the orjson and msgspec JSON WebSocket consumers, the dummy channel layer, get_channel_layer, CurrentSiteMiddleware, and ThreadSensitiveMiddleware.
---

# channels-extensions

Official channels-extensions skill for using the library's current APIs and
conventions in Django Channels projects.

Use this skill when changing a Django application where `channels-extensions`
is already installed. It describes consumer-side integration and usage; do not
modify the channels-extensions library itself unless the user asks to change
the library.

## Quick Reference

- Faster JSON WebSocket consumers: `channels_extensions.contrib.orjson` (extra
  `orjson`) or `channels_extensions.contrib.msgspec` (extra `msgspec`); see
  [JSON WebSocket consumers](#json-websocket-consumers).
- A channel layer that drops every message:
  `channels_extensions.layers.DummyChannelLayer`; see
  [Channel layers](#channel-layers).
- `channels_extensions.layers.get_channel_layer(alias)` raises
  `ImproperlyConfigured` for unknown aliases instead of returning `None`.
- `scope["site"]` with `channels_extensions.sites.CurrentSiteMiddleware`; see
  [Middlewares](#middlewares).
- One thread-sensitive context per connection with
  `channels_extensions.middleware.ThreadSensitiveMiddleware`; see
  [Middlewares](#middlewares).

## JSON WebSocket consumers

Both modules provide `JsonWebsocketConsumer` and `AsyncJsonWebsocketConsumer`,
drop-in replacements for the classes in `channels.generic.websocket`. Subclass
them exactly as the Channels ones; only `encode_json` and `decode_json`
change.

```python
from channels_extensions.contrib.msgspec import AsyncJsonWebsocketConsumer


class ChatConsumer(AsyncJsonWebsocketConsumer):
    async def receive_json(self, content, **kwargs):
        await self.send_json(content)
```

- `contrib.orjson` needs `channels-extensions[orjson]` and encodes Django types
  (lazy translation strings, `Decimal`, `timedelta`) with `django-orjson`.
- `contrib.msgspec` needs `channels-extensions[msgspec]` and encodes Django
  types (lazy translation strings, `SafeString`) with `django-msgspec`.
- Values neither library can encode raise `TypeError`, as with the standard
  library `json`.
- Do not import a `contrib` module unless its extra is installed.
- `channels_extensions.consumers` is a deprecated alias of
  `channels_extensions.contrib.orjson`; to migrate, follow the
  `channels-extensions-upgrade` skill.

## Channel layers

`DummyChannelLayer` accepts every operation and delivers nothing: `receive`
never returns. Use it where a layer must be configured but messages are not
needed, such as tests or processes that never consume:

```python
CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_extensions.layers.DummyChannelLayer",
    }
}
```

## Middlewares

Both middlewares work for `http` and `websocket` scopes.

`CurrentSiteMiddleware` adds the current `django.contrib.sites` `Site` to
`scope["site"]`, unless already set. It needs `django.contrib.sites` in
`INSTALLED_APPS` and `SITE_ID`.

`ThreadSensitiveMiddleware` runs each connection in its own
`asgiref.sync.ThreadSensitiveContext`, so ORM calls of different connections do
not wait for each other, and closes the database connections opened in that
context when the connection ends. Place it outermost:

```python
application = ProtocolTypeRouter(
    {
        "http": ThreadSensitiveMiddleware(get_asgi_application()),
        "websocket": ThreadSensitiveMiddleware(
            AllowedHostsOriginValidator(AuthMiddlewareStack(CurrentSiteMiddleware(URLRouter(websocket_urlpatterns))))
        ),
    }
)
```

Every WebSocket that queried the database then holds a connection until it
closes, so size the connection pool for the number of concurrent sockets.

## Troubleshooting

An `ImportError` from `channels_extensions.contrib` means the matching extra is
not installed. If connections block each other on database access, check that
`ThreadSensitiveMiddleware` wraps the whole application. For the complete
reference, consult the installed package's README and source.
