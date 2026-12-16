def test_successful(config, registered_user) -> None:
    response = config.post_json(
        url="/auth/login",
        params=registered_user,
        status=200,
    )

    assert response.json["auth"]["email"] == registered_user["email"]
    assert isinstance(response.json["token"], str)
    assert response.json["token"] != ""

def test_failed_with_credentials(config) -> None:
    response = config.post_json(
        url="/auth/login",
        params={
            "email": "adasdka;d",
            "password": "oadpoaidaosd",
        },
        status=401,
    )

    assert response.json == {
        "error": "Invalid email or password",
    }


