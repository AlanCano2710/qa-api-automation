import pytest

from utils import load_json


@pytest.mark.smoke
def test_get_users_returns_200(reqres_client, reqres_public_access):
    """
    Verify list users endpoint returns a successful response and expected pagination shape.
    """

    data = load_json("reqres_get_users_page_2.json")

    # ReqRes legacy endpoint supports pagination via `page` and `per_page`.
    response = reqres_client.get("/api/users", params=data["query"])
    assert response.status_code == data["expected"]["status_code"]

    body = response.json()
    assert body["page"] == data["expected"]["page"]
    assert body["per_page"] == data["expected"]["per_page"]
    assert body["total"] == data["expected"]["total"]
    assert body["total_pages"] == data["expected"]["total_pages"]

    assert isinstance(body["data"], list)
    assert len(body["data"]) == data["expected"]["data_count"]


@pytest.mark.smoke
def test_get_single_user_returns_correct_data(reqres_client, reqres_public_access):
    """
    Verify the response payload for a specific user id contains expected stable identity fields.
    """

    data = load_json("reqres_get_user_2_expected.json")
    expected = data["expected"]
    user_id = expected["data"]["id"]

    response = reqres_client.get(f"/api/users/{user_id}")
    assert response.status_code == expected["status_code"]

    body = response.json()
    actual_user = body["data"]

    assert actual_user["id"] == expected["data"]["id"]
    assert actual_user["email"] == expected["data"]["email"]
    assert actual_user["first_name"] == expected["data"]["first_name"]
    assert actual_user["last_name"] == expected["data"]["last_name"]


@pytest.mark.smoke
def test_post_login_returns_token(reqres_client, reqres_public_access):
    """
    Verify login endpoint returns a token when using valid demo credentials.
    """

    data = load_json("reqres_login_valid.json")
    payload = data["payload"]
    expected = data["expected"]

    response = reqres_client.post("/api/login", json=payload)
    assert response.status_code == expected["status_code"]

    body = response.json()
    assert "token" in body
    assert isinstance(body["token"], str)
    assert body["token"] != ""


@pytest.mark.smoke
def test_invalid_login_returns_error(reqres_client, reqres_public_access):
    """
    Verify invalid login attempts return a structured error with a 400 status code.
    """

    data = load_json("reqres_login_invalid.json")
    payload = data["payload"]
    expected = data["expected"]

    response = reqres_client.post("/api/login", json=payload)
    assert response.status_code == expected["status_code"]

    body = response.json()
    assert expected["error_field"] in body

    # Error messages are stable for legacy endpoints, but still include the payload for easier debugging.
    assert body[expected["error_field"]], f"Expected a non-empty `{expected['error_field']}` field. Response body: {body}"
