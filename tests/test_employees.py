"""
Tests for /api/v1/employees endpoints.
"""

SAMPLE_STUDENT = {
    "first_name": "Alice",
    "last_name": "Smith",
    "email": "alice@example.com",
    "course": "Computer Science",
}


def test_create_employee(client, auth_headers):
    resp = client.post("/api/v1/employees", json=SAMPLE_STUDENT, headers=auth_headers)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["employee"]["email"] == "alice@example.com"


def test_list_employees(client, auth_headers):
    client.post("/api/v1/employees", json=SAMPLE_STUDENT, headers=auth_headers)
    resp = client.get("/api/v1/employees", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json()["count"] >= 1


def test_get_employee(client, auth_headers):
    create_resp = client.post("/api/v1/employees", json={
        **SAMPLE_STUDENT, "email": "bob@example.com"
    }, headers=auth_headers)
    sid = create_resp.get_json()["employee"]["id"]

    resp = client.get(f"/api/v1/employees/{sid}", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json()["id"] == sid


def test_update_employee(client, auth_headers):
    create_resp = client.post("/api/v1/employees", json={
        **SAMPLE_STUDENT, "email": "charlie@example.com"
    }, headers=auth_headers)
    sid = create_resp.get_json()["employee"]["id"]

    resp = client.put(f"/api/v1/employees/{sid}", json={
        "course": "Mathematics"
    }, headers=auth_headers)
    assert resp.status_code == 200
    assert resp.get_json()["employee"]["course"] == "Mathematics"


def test_delete_employee(client, auth_headers):
    create_resp = client.post("/api/v1/employees", json={
        **SAMPLE_STUDENT, "email": "dave@example.com"
    }, headers=auth_headers)
    sid = create_resp.get_json()["employee"]["id"]

    resp = client.delete(f"/api/v1/employees/{sid}", headers=auth_headers)
    assert resp.status_code == 200

    resp = client.get(f"/api/v1/employees/{sid}", headers=auth_headers)
    assert resp.status_code == 404


def test_employees_require_auth(client):
    resp = client.get("/api/v1/employees")
    assert resp.status_code == 401
