# channels-extensions

[![PyPI - Version](https://img.shields.io/pypi/v/channels-extensions.svg)](https://pypi.org/project/channels-extensions)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/channels-extensions.svg)](https://pypi.org/project/channels-extensions)

Following the [Library Skills](https://library-skills.io/) project, the
installed package includes Agent Skills under `channels_extensions/.agents/skills/`
to help coding agents work with the library in Django Channels projects:
`channels-extensions` to integrate and use it, and `channels-extensions-upgrade`
to move a project off deprecated or removed APIs when upgrading.

-----

## Installation

```console
pip install channels-extensions
```

The JSON consumers need an optional extra, depending on the JSON library you want:

```console
pip install channels-extensions[orjson]
pip install channels-extensions[msgspec]
```

## Usage

### DummyChannelLayer
`DummyChannelLayer` is an almost no-op implementation of `BaseChannelLayer`. Messages sent to it are never available, and `receive` never returns.

All methods work as checkpoints to the event loop, yielding control back to it at least once.

```python
CHANNEL_LAYERS = {
    "dummy": {
        "BACKEND": "channels_extensions.layers.DummyChannelLayer",
    }
}
```

### get_channel_layer
This is simply a version of channels `get_channel_layer`, but it raises an `ImproperlyConfigured` if the alias does not exist.

### CurrentSiteMiddleware
A middleware that mimics django's `CurrentSiteMiddleware`. It adds the current site, from `SITE_ID`, under a `site` key of the scope:
```python
class EchoSiteConsumer(AsyncConsumer):
    async def websocket_connect(self, event):
        await self.send(
            {
                "type": "websocket.accept",
            }
        )

    async def websocket_receive(self, event):
        await self.send(
            {
                "type": "websocket.send",
                "text": self.scope["site"].domain,
            }
        )


application = ProtocolTypeRouter(
    {
        "websocket": AllowedHostsOriginValidator(
            AuthMiddlewareStack(
                CurrentSiteMiddleware(
                    URLRouter(
                        [
                            path("echo/", EchoSiteConsumer.as_asgi()),
                        ]
                    )
                )
            )
        ),
    }
)
```

### ThreadSensitiveMiddleware
By default, every `sync_to_async(thread_sensitive=True)` call (the ORM, the async ORM) runs on a single process-wide thread, so concurrent connections block each other. This middleware runs each connection inside its own `asgiref.sync.ThreadSensitiveContext`, and closes the database connections opened on that context's thread when the connection ends, persistent ones (`CONN_MAX_AGE`) included.

Place it as the outermost middleware, for both `http` and `websocket`:
```python
application = ProtocolTypeRouter(
    {
        "http": ThreadSensitiveMiddleware(get_asgi_application()),
        "websocket": ThreadSensitiveMiddleware(
            AllowedHostsOriginValidator(AuthMiddlewareStack(URLRouter(websocket_urlpatterns)))
        ),
    }
)
```

Each WebSocket that queried the database now holds a connection until it closes, so make sure your connection pool (e.g. `max_size`) fits the number of concurrent sockets.

### JSON WebSocket consumers
Drop-in replacements for channels' `JsonWebsocketConsumer` and `AsyncJsonWebsocketConsumer` that encode and decode JSON with a faster library:

- `channels_extensions.contrib.orjson` uses [`orjson`](https://github.com/ijl/orjson), with [`django-orjson`](https://github.com/adamchainz/django-orjson) to encode Django types (requires the `orjson` extra).
- `channels_extensions.contrib.msgspec` uses [`msgspec`](https://github.com/jcrist/msgspec), with [`django-msgspec`](https://github.com/adamchainz/django-msgspec) to encode Django types (requires the `msgspec` extra).

```python
from channels_extensions.contrib.msgspec import AsyncJsonWebsocketConsumer


class EchoConsumer(AsyncJsonWebsocketConsumer):
    async def receive_json(self, content, **kwargs):
        await self.send_json(content)
```

`channels_extensions.consumers` is a deprecated alias of `channels_extensions.contrib.orjson`.

## License

`channels-extensions` is distributed under the terms of the [MIT](https://spdx.org/licenses/MIT.html) license.
