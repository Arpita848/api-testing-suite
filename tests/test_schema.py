import requests
import json
from jsonschema import validate

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_user_schema_validation():
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 200

    data = response.json()
    schema = json.load(open("schemas/user_schema.json"))

    validate(instance=data, schema=schema)   # 🚀 schema-based validation
