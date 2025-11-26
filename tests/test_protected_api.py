import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_users_authorized(auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = requests.get(f"{BASE_URL}/users", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_get_single_user_authorized(auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = requests.get(f"{BASE_URL}/users/1", headers=headers)
    assert response.status_code == 200
    assert "email" in response.json()
