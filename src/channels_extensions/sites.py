"""Site-related ASGI middlewares."""

from __future__ import annotations

# Python 3.15+: defer importing these modules until first use, so this module can be imported before the app
# registry is ready.
__lazy_modules__ = ["channels.db", "django.contrib.sites.models"]

from typing import TYPE_CHECKING, Any

from channels.db import database_sync_to_async
from channels.middleware import BaseMiddleware
from django.contrib.sites.models import Site

from ._compat import override

if TYPE_CHECKING:
    from asgiref.typing import ASGIReceiveCallable, ASGISendCallable


class CurrentSiteMiddleware(BaseMiddleware):
    """Middleware that adds the current Site object to the scope."""

    @override
    async def __call__(self, scope: dict[str, Any], receive: ASGIReceiveCallable, send: ASGISendCallable) -> Any:  # type: ignore[override]
        """Add ``site`` to a copy of the scope, if missing, and call the inner application."""
        if "site" not in scope:
            scope = scope | {"site": await database_sync_to_async(Site.objects.get_current)()}
        return await super().__call__(scope, receive, send)  # type: ignore[arg-type]
