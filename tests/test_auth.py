def test_auth_token_generation(auth_token):
    assert isinstance(auth_token, str)
    print("Generated Token:", auth_token)
