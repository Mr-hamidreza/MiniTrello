import pytest
from django.urls import reverse
from pytest_django.fixtures import client
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.mark.django_db
def test_duplicate_email():
    client = APIClient()

    register_url = reverse("accounts:register")
    data = {
        "username": "first",
        "email": "dup@example.com",
        "password": "StrongPass123!",
        "password2": "StrongPass123!",
        "preferred_language": "english",
    }

    u1 = client.post(register_url, data, format='json')
    assert u1.status_code == 201, f"First register failed: {u1.status_code} {u1.data}"

    data2 = {
        "username": "second",
        "email": "dup@example.com",
        "password": "StrongPass123!",
        "password2": "StrongPass123!",
        "preferred_language": "english",
    }
    r2 = client.post(register_url, data2, format="json")
    assert r2.status_code == 400, f"Expected 400 for duplicate email, got {r2.status_code} {r2.data}"
    assert "email" in r2.data
    assert any("already exists" in str(msg).lower() or "already" in str(msg).lower() for msg in r2.data["email"])