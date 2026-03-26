import pytest


@pytest.mark.smoke
def test_get_users_returns_200(reqres_client, reqres_public_access):
    """
    Verify list users endpoint returns a successful response and expected pagination shape.
    """

    # ReqRes legacy endpoint supports pagination via `page` and `per_page`.
    response = reqres_client.get("/api/users", params={"page": 2})
    assert response.status_code == 200

    body = response.json()
    assert body["page"] == 2
    assert body["per_page"] == 6
    assert body["total"] == 12
    assert body["total_pages"] == 2

    assert isinstance(body["data"], list)
    assert len(body["data"]) == 6


@pytest.mark.smoke
def test_get_single_user_returns_correct_data(reqres_client, reqres_public_access):
    """
    Verify the response payload for a specific user id contains expected stable identity fields.
    """

    response = reqres_client.get("/api/users/2")
    assert response.status_code == 200

    body = response.json()
    data = body["data"]

    assert data["id"] == 2
    assert data["email"] == "janet.weaver@reqres.in"
    assert data["first_name"] == "Janet"
    assert data["last_name"] == "Weaver"


@pytest.mark.smoke
def test_post_login_returns_token(reqres_client, reqres_public_access):
    """
    Verify login endpoint returns a token when using valid demo credentials.
    """

    payload = {"email": "eve.holt@reqres.in", "password": "cityslicka"}
    response = reqres_client.post("/api/login", json=payload)
    assert response.status_code == 200

    body = response.json()
    assert "token" in body
    assert isinstance(body["token"], str)
    assert body["token"] != ""


@pytest.mark.smoke
def test_invalid_login_returns_error(reqres_client, reqres_public_access):
    """
    Verify invalid login attempts return a structured error with a 400 status code.
    """

    payload = {"email": "peter@klaven", "password": "wrong"}
    response = reqres_client.post("/api/login", json=payload)
    assert response.status_code == 400

    body = response.json()
    assert "error" in body

    # Error messages are stable for legacy endpoints, but still include the payload for easier debugging.
    assert body["error"], f"Expected a non-empty `error` field. Response body: {body}"
