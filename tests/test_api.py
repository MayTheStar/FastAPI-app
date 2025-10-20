import os
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_ping():
    r = client.get("/ping")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_users_crud():
    # create
    r = client.post("/users/", json={"name": "May", "email": "may@example.com", "password": "secret123"})
    assert r.status_code == 201
    user = r.json()
    assert user["name"] == "May"

    # list
    r = client.get("/users/")
    assert r.status_code == 200
    assert len(r.json()) >= 1

    # get
    uid = user["id"]
    r = client.get(f"/users/{uid}")
    assert r.status_code == 200

    # update (PUT partial allowed by model_copy with exclude_unset)
    r = client.put(f"/users/{uid}", json={"name": "May Bader"})
    assert r.status_code == 200
    assert r.json()["name"] == "May Bader"

def test_items_crud():
    # create user to own items
    r = client.post("/users/", json={"name": "Ali", "email": "ali@example.com", "password": "secret123"})
    uid = r.json()["id"]
    # create item
    r = client.post(f"/items/?owner_id={uid}", json={"title": "Book", "description": "A great one"})
    assert r.status_code == 201
    item = r.json()
    assert item["title"] == "Book"

    # get item
    r = client.get(f"/items/{item['id']}")
    assert r.status_code == 200

    # patch item
    r = client.patch(f"/items/{item['id']}", json={"description": "Updated"})
    assert r.status_code == 200
    assert r.json()["description"] == "Updated"