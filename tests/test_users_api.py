import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_user(user_id):
    response = requests.get(f"{BASE_URL}/users/{user_id}")
    assert response.status_code == 200
    user = response.json()
    assert user["id"] == user_id
    assert "email" in user

def test_get_users_list():
    response = requests.get(f"{BASE_URL}/users")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_single_user():
    response = requests.get(f"{BASE_URL}/users/1")
    data = response.json()

    assert response.status_code == 200
    assert data["id"] == 1
    assert "email" in data


def test_user_not_found():
    response = requests.get(f"{BASE_URL}/users/999")
    assert response.status_code == 404 or response.status_code == 200  # API returns empty list


def test_create_user():
    payload = {"name": "Arpita", "role": "Software Intern"}
    response = requests.post(f"{BASE_URL}/users", json=payload)

    assert response.status_code == 201
    assert response.json()["name"] == "Arpita"


def test_update_user():
    payload = {"name": "Arpita Updated", "role": "QA Engineer"}
    response = requests.put(f"{BASE_URL}/users/1", json=payload)

    assert response.status_code == 200
    assert response.json()["name"] == "Arpita Updated"


def test_delete_user():
    response = requests.delete(f"{BASE_URL}/users/1")
    assert response.status_code == 200 or response.status_code == 204
