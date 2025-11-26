import pytest

# 🔹 Shared fixture for all tests
@pytest.fixture(scope="session")
def auth_token():
    token = "dummy-token-123456"  # simulate a real JWT
    return token
