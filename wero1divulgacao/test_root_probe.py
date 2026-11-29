from fastapi.testclient import TestClient

from wero1divulgacao.app import app


def test_root_get_is_safe_health_probe():
    response = TestClient(app).get("/")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "wero1divulgacao",
        "mode": "staging",
        "publication_enabled": False,
    }


def test_root_head_is_safe_health_probe_without_body():
    response = TestClient(app).head("/")

    assert response.status_code == 200
    assert response.content == b""
