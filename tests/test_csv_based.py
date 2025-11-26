import csv
import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def load_ids():
    with open("data/user_ids.csv") as file:
        return [int(row[0]) for row in csv.reader(file)]

@pytest.mark.parametrize("user_id", load_ids())
def test_user_from_csv(user_id):
    response = requests.get(f"{BASE_URL}/users/{user_id}")
    assert response.status_code == 200
    assert "email" in response.json()
