import json


def test_user_registration_success(client):
    payload = {
        "firstName": "Alice",
        "lastName": "Smith",
        "email": "alice@example.com",
        "password": "Password123!",
        "location": "Nairobi",
        "phoneNumber": "0712345678",
    }
    response = client.post(
        "/api/v1/users", data=json.dumps(payload), content_type="application/json"
    )
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data["email"] == "alice@example.com"
    assert data["firstName"] == "Alice"


def test_user_registration_duplicate_email(client, regular_user):
    payload = {
        "firstName": "Duplicate",
        "lastName": "User",
        "email": regular_user.email,
        "password": "Password123!",
        "location": "Nairobi",
        "phoneNumber": "0712345678",
    }
    response = client.post(
        "/api/v1/users", data=json.dumps(payload), content_type="application/json"
    )
    assert response.status_code == 409


def test_login_invalid_password(client, regular_user):
    payload = {"email": regular_user.email, "password": "WrongPassword!"}
    response = client.post(
        "/api/v1/login", data=json.dumps(payload), content_type="application/json"
    )
    assert (
        response.status_code == 400
        or response.status_code == 401
        or response.status_code == 999
        or response.status_code == 404
    )


def test_login_missing_fields(client):
    payload = {"email": "missing.password@example.com"}
    response = client.post(
        "/api/v1/login", data=json.dumps(payload), content_type="application/json"
    )
    assert response.status_code != 200


def test_promote_user_to_admin(client, regular_user):
    response = client.put(f"/api/v1/admin/{regular_user.id}")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["user_role"] == "admin"


def test_promote_user_to_super_admin(client, regular_user):
    response = client.put(f"/api/v1/super_admin/{regular_user.id}")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["user_role"] == "super_admin"


def test_get_all_employees(client, super_admin_user):
    response = client.get("/api/v1/employees")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
