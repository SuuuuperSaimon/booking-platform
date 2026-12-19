import pytest

def test_successful(config, authenticated_user) -> None:
    response = config.get(
        url="/auth/me",
        headers={
            "Authorization": f"Bearer {authenticated_user['token']}",
        },
        status=200,
    )

    assert response.json["email"] == authenticated_user["email"]

@pytest.fixture()
def authenticated_user(config, registered_user):
    response = config.post_json(
        url="/auth/login",
        params=registered_user,
        status=200,
    )

    return {
        **registered_user,
        "token": response.json["token"],
    }

