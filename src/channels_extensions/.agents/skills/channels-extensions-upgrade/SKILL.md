---
name: channels-extensions-upgrade
description: Official channels-extensions upgrade guidance. Use when upgrading channels-extensions in a Django Channels project, or when fixing deprecation warnings or errors from imports or settings it no longer supports, such as channels_extensions.consumers.
---

# Upgrade channels-extensions

Use this skill when upgrading `channels-extensions` in a Django project, or
when the project emits deprecation warnings from it. It changes the project's
code, never the channels-extensions library itself.

1. Find the installed version (`pip show channels-extensions`, or the lock
   file) and the target version.
2. Apply, in order, every section below whose version is newer than the
   installed one and not newer than the target. `Unreleased` describes changes
   not yet published.
3. Run the project's tests, with deprecation warnings shown
   (`python -W error::DeprecationWarning -m pytest`, or the project's test
   command), and fix what remains.

For how to use the current APIs, follow the `channels-extensions` skill.

## Unreleased

### `channels_extensions.consumers` moved to `channels_extensions.contrib.orjson`

`channels_extensions.consumers` still works, but its `JsonWebsocketConsumer`
and `AsyncJsonWebsocketConsumer` are deprecated: instantiating or subclassing
them emits a `DeprecationWarning`, and type checkers that report deprecations
(for example mypy with `enable_error_code = ["deprecated"]`) flag them. It will be
removed in a future major version.

Find the affected code:

```console
grep -rnE "channels_extensions(\.consumers|\s+import\s+.*\bconsumers\b)" --include=*.py .
```

The pattern misses multi-line imports, such as `consumers` inside
`from channels_extensions import (...)`; step 3 catches those.

Rewrite the imports; the classes behave the same:

```python
# Before
from channels_extensions.consumers import AsyncJsonWebsocketConsumer

# After
from channels_extensions.contrib.orjson import AsyncJsonWebsocketConsumer
```

Keep the `orjson` extra in the project's dependencies
(`channels-extensions[orjson]`): `contrib.orjson` needs it.

To use `msgspec` instead, depend on `channels-extensions[msgspec]` and import
from `channels_extensions.contrib.msgspec`. The output can differ: for
example, `timedelta(seconds=3)` becomes `"PT3S"` instead of
`"P0DT00H00M03S"`, and non-string dict keys are accepted instead of raising
`TypeError`. Check what the consumers send, and what their clients expect,
before switching.
