"""The API document lists calls. A directory of APIs once listed the site icon as an API of its own."""

from atlas.main import app


def test_no_pages_or_images_among_the_operations():
    paths = app.openapi()["paths"]
    served = {route.path for route in app.routes}
    for path in ("/", "/embed", "/favicon.svg"):
        assert path in served and path not in paths, path
    assert "/api/v1/snapshot" in paths and "/health" in paths
