# Contributing to channels-extensions

## Setup

Install [Hatch](https://hatch.pypa.io/) 1.18 or newer. It manages every environment,
so there is no virtual environment to create or activate.

Changes must work on every Python, Django and Channels version declared in `pyproject.toml`.

## Project structure

- Application code lives in `src/channels_extensions/`. It is a set of small, independent
  extensions for Django Channels (channel layers, consumers, ASGI middlewares); keep each
  module self-contained.
- Integrations with optional third-party packages live in `src/channels_extensions/contrib/`
  and are installed through extras (`msgspec`, `orjson`). Never import them from the rest
  of the package.
- Tests live in `tests/` and use the Django project in `testproj/`.

## Checks

CI runs all of these:

```console
hatch test                            # current Python
hatch test tests/test_layers.py       # a single file
hatch test --all                      # the full Python/Django matrix
hatch check code                      # Ruff lint
hatch check fmt                       # Ruff formatting
hatch check types                     # mypy and Pyrefly, strict mode
hatch run deptry .                    # dependency declarations
```

## Tests

Every behavior change needs tests:

- Group the tests for a class or module in one `Test<Name>` class, with methods named
  `test_<method>_<scenario>`, in the same order as the source file.
- Cover both the synchronous and the asynchronous variant of an API.
- Mark tests that touch the database with `pytest.mark.django_db`, and use mocks for the
  ASGI `receive`, `send` and `inner` callables.

## Conventions

- Preserve strict typing and the existing type annotations.
- Follow the Ruff configuration, including the 120-character line limit.
- Keep synchronous and asynchronous variants of a paired API behaviorally equivalent.
- Use Django and Channels APIs (`channels.db`, `channels.middleware.BaseMiddleware`,
  `asgiref.sync`) instead of reimplementing them.
- Use `asyncio_extensions.TaskGroup` instead of `asyncio.TaskGroup` (enforced by Ruff).
- ASGI middlewares must work for both `http` and `websocket` scopes unless documented
  otherwise.

## GitHub Actions

- Every action used in `.github/workflows/` (and local `action.yml` files) is pinned by
  `.github/workflows/actions.lock`, managed by the `gh actions-lock` extension.
- After editing a workflow or `action.yml`, run `gh actions-lock` and commit the lockfile in
  the same change. Never edit `actions.lock` by hand.
- Check with `gh actions-lock --verify` (read-only). If a tag moved upstream, investigate
  before running `gh actions-lock --relock`; never use `--accept-moved` without confirming
  why the commit disappeared.
- New workflows must declare minimal `permissions` and use `persist-credentials: false` on
  `actions/checkout`.

## Documentation

- Update `README.md` when a change affects documented behavior, public APIs,
  configuration, installation, or usage.
- Add user-visible changes to the `[Unreleased]` section of `CHANGELOG.md`.

## Pull requests

Keep them small and focused. Describe what changed and why, how it was tested, and any breaking changes or actions
required from users.

## Issues

Include the channels-extensions, Python, Django and Channels versions, steps to reproduce,
the expected and observed behavior, and any traceback. Leave out tokens, credentials, and
private data.
