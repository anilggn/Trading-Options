import os
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["JWT_SECRET_KEY"] = "test-secret"

from fastapi.testclient import TestClient
from app.db.session import Base, engine
from app.main import app
from app import models  # noqa: F401

Base.metadata.create_all(bind=engine)
client = TestClient(app)

def test_register_login_and_me_flow():
    response = client.post("/api/auth/register", json={"email": "trader@example.com", "password": "secure-password", "full_name": "Demo Trader"})
    assert response.status_code == 201
    assert response.json()["email"] == "trader@example.com"

    duplicate = client.post("/api/auth/register", json={"email": "trader@example.com", "password": "secure-password"})
    assert duplicate.status_code == 409

    login = client.post("/api/auth/login", data={"username": "trader@example.com", "password": "secure-password"})
    assert login.status_code == 200
    token = login.json()["access_token"]

    me = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["full_name"] == "Demo Trader"
