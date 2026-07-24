from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.user import User


def test_dev_login_persists_user_and_returns_working_token(
    client: TestClient, db_session: Session
) -> None:
    response = client.post(
        "/api/v1/auth/dev-login",
        json={"external_id": "student-001", "nickname": "测试同学"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    assert body["data"]["user"]["nickname"] == "测试同学"
    assert body["data"]["user"]["verification_status"] == "UNVERIFIED"
    assert db_session.scalar(select(func.count()).select_from(User)) == 1

    me_response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {body['data']['access_token']}"},
    )
    assert me_response.status_code == 200
    assert me_response.json()["data"]["id"] == body["data"]["user"]["id"]


def test_dev_login_is_idempotent_for_same_external_id(
    client: TestClient, db_session: Session
) -> None:
    for nickname in ("旧昵称", "新昵称"):
        response = client.post(
            "/api/v1/auth/dev-login",
            json={"external_id": "same-user", "nickname": nickname},
        )
        assert response.status_code == 200

    assert db_session.scalar(select(func.count()).select_from(User)) == 1
    user = db_session.scalar(select(User))
    assert user is not None
    assert user.nickname == "新昵称"


def test_dev_login_validates_external_id(client: TestClient) -> None:
    response = client.post(
        "/api/v1/auth/dev-login",
        json={"external_id": "含中文", "nickname": "测试"},
    )
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"


def test_me_requires_authentication(client: TestClient) -> None:
    response = client.get("/api/v1/auth/me")
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "AUTHENTICATION_REQUIRED"

