from typing import Any

import pytest


@pytest.fixture(params=["http", "websocket"])
def scope(request: pytest.FixtureRequest) -> dict[str, Any]:
    """An ASGI scope of each type the middlewares must support."""
    return {"type": request.param}
