from fastapi.testclient import TestClient


def test_health_reports_database_and_redis(client: TestClient) -> None:
    response = client.get("/health", headers={"X-Request-ID": "health-test"})

    assert response.status_code == 200
    assert response.headers["X-Request-ID"] == "health-test"
    assert response.json() == {
        "success": True,
        "data": {
            "status": "healthy",
            "environment": "test",
            "services": {
                "postgres": {"status": "up", "detail": None},
                "redis": {"status": "up", "detail": None},
            },
        },
        "message": "ok",
        "request_id": "health-test",
        "error": None,
    }


def test_unknown_route_uses_unified_error(client: TestClient) -> None:
    response = client.get("/not-found")

    assert response.status_code == 404
    body = response.json()
    assert body["success"] is False
    assert body["error"]["code"] == "HTTP_ERROR"
    assert body["request_id"]

