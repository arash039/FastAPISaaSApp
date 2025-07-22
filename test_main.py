import pytest
from fastapi.testclient import TestClient
from db_connection import get_session
from main import app

@pytest.fixture
def client(session):
	app.dependency_overrides[get_session] = lambda: session
	testclient = TestClient(app)
	return testclient

def test_endpoint_add_user(client):
	user = {
		"username": "arash",
		"password": "arash12345",
		"email": "arash@gmail.com"
	}

	response = client.post("/register/user", json=user)
	assert response.status_code == 201
	assert response.json() == {
		"message": "user_created",
		"user": {
			"email": "arash@gmail.com",
			"username": "arash",			
		},
	}