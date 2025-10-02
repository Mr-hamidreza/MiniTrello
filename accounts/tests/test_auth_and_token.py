import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.mark.django_db
def test_register_and_obtain_jwt_tokens():
    client = APIClient()

    register_url = reverse("accounts:register")
    register_data = {
        "username": "user",
        "email": "user@example.com",
        "password": "StrongPass123!",
        "password2": "StrongPass123!",
        "preferred_language": "english",
    }
    resp = client.post(register_url, register_data, format="json")
    assert resp.status_code == 201, f"Registration failed: {resp.status_code} {resp.data}"
    assert "access" in resp.data and "refresh" in resp.data, f"tokens missing in register response: {resp.data}"

    assert User.objects.filter(username="user").exists()
