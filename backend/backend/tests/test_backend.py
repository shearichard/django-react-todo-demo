import pytest
from http import HTTPStatus

def test_favicon_get(client):
    response = client.get("/favicon.ico")

    assert response.status_code == HTTPStatus.OK
    assert response["Cache-Control"] == "max-age=86400, immutable, public"
    assert response["Content-Type"] == "image/vnd.microsoft.icon"
    assert len(response.getvalue()) > 0

