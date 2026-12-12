# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.1.0] - 2026-12-12

### Added

- A `channels-extensions` Agent Skill, following the [Library Skills](https://library-skills.io/) project, bundled with the package for integrating and using the library in Django Channels projects.
- `channels_extensions.contrib.msgspec` with `JsonWebsocketConsumer` and `AsyncJsonWebsocketConsumer` backed by `msgspec` and `django-msgspec`, available through the new `msgspec` extra.
- A `channels-extensions-upgrade` Agent Skill, bundled with the package, with the steps to move a project off deprecated or removed APIs.

### Changed

- The `orjson`-backed consumers moved to `channels_extensions.contrib.orjson`.
- `CurrentSiteMiddleware` no longer holds a process-wide lock while looking up the site, so concurrent connections do not wait for each other.
- On Python 3.15+, `channels_extensions.sites` also imports `channels.db` lazily.

### Deprecated

- `channels_extensions.consumers`; import from `channels_extensions.contrib.orjson` instead.

### Fixed

- Declare `channels>=4.2` as the minimum supported version; the 1.0.0 `ThreadSensitiveMiddleware` did not import with older ones.
- `ThreadSensitiveMiddleware` now closes every database connection opened on the context's thread when the connection ends. It used to close only expired ones, so persistent connections (`CONN_MAX_AGE` above 0 or `None`) were left open, and never reused, until garbage collected.
- `DummyChannelLayer.new_channel` now yields to the event loop, like the other methods.
- The `ImproperlyConfigured` raised by `get_channel_layer` now names the missing alias instead of a literal `{alias}`.

## [1.0.0] - 2026-11-17

### Added

- `ThreadSensitiveMiddleware`, which runs each connection in its own `ThreadSensitiveContext` and closes the database connections opened on that context's thread when the connection ends.
- Support for Python 3.15 and Django 6.1 (Django 6.1 is the only supported version on Python 3.15).

### Changed

- On Python 3.15+, `consumers`, `layers`, `middleware` and `sites` use lazy imports (`__lazy_modules__`). In particular, `channels_extensions.sites` can now be imported before the Django app registry is ready.
- Development Status classifier is now `Production/Stable`.

### Fixed

- `JsonWebsocketConsumer.encode_json` now uses `django_orjson.default`, matching `AsyncJsonWebsocketConsumer`.

## [0.0.1] - 2026-07-28

### Added

- This CHANGELOG file.
- `DummyChannelLayer` empty channel layer implementation
- `get_channel_layer` shortcut which raises an error for missing aliases
- `CurrentSiteMiddleware` that mimics django's own `CurrentSiteMiddleware`
- `JsonWebsocketConsumer` and `AsyncJsonWebsocketConsumer` for `orjson`-backed WebSocket JSON handling

[unreleased]: https://github.com/hartungstenio/channels-extensions/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/hartungstenio/channels-extensions/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/hartungstenio/channels-extensions/compare/v0.0.1...v1.0.0
[0.0.1]: https://github.com/hartungstenio/channels-extensions/releases/tag/v0.0.1
