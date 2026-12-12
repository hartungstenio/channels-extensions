from typing import Any
from unittest import mock

import pytest
from asgiref.sync import async_to_sync
from django.contrib.sites.models import Site
from pytest_django.fixtures import Settings

from channels_extensions.sites import CurrentSiteMiddleware

pytestmark = pytest.mark.django_db


class TestCurrentSiteMiddleware:
    def test_call_adds_site(self, scope: dict[str, Any], settings: Settings) -> None:
        receive = mock.AsyncMock()
        send = mock.AsyncMock()
        inner = mock.AsyncMock()
        expected_site, _ = Site.objects.get_or_create(domain="example.com")
        settings.SITE_ID = expected_site.pk
        expected_scope = scope | {"site": expected_site}

        middleware = CurrentSiteMiddleware(inner)
        async_to_sync(middleware)(scope, receive, send)

        inner.assert_awaited_once_with(expected_scope, receive, send)
        assert "site" not in scope

    def test_call_site_already_in_scope(self, scope: dict[str, Any], settings: Settings) -> None:
        site, _ = Site.objects.get_or_create(domain="example.com")
        scope["site"] = site
        receive = mock.AsyncMock()
        send = mock.AsyncMock()
        inner = mock.AsyncMock()

        settings.SITE_ID = site.pk

        middleware = CurrentSiteMiddleware(inner)
        async_to_sync(middleware)(scope, receive, send)

        inner.assert_awaited_once_with(scope, receive, send)
