import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.mark.django_db
def test_me_endpoint_returns_logged_in_user():
    client = APIClient()

    reg_url = reverse("accounts:register")
    data = {
        "username": "me_user",
        "email": "me_user@example.com",
        "password": "StrongPass123!",
        "password2": "StrongPass123!",
        "preferred_language": "english",
    }
    r = client.post(reg_url, data, format="json")
    assert r.status_code == 201, r.data

    token_url = reverse("accounts:token_obtain_pair")
    token_resp = client.post(token_url, {"username": "me_user", "password": "StrongPass123!"}, format="json")
    assert token_resp.status_code == 200, token_resp.data
    access = token_resp.data["access"]

    client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
    me_url = reverse("accounts:me")
    me_resp = client.get(me_url)
    assert me_resp.status_code == 200, f"/me failed: {me_resp.status_code} {me_resp.data}"
    assert me_resp.data["email"] == data["email"]
    assert me_resp.data["username"] == data["username"]
    assert me_resp.data["preferred_language"] == data["preferred_language"]