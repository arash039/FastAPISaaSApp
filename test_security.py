import pytest
from security import authenticate_user
from rbac import only_premium_user_can_access, get_premium_user
from fastapi import HTTPException

def test_authenticate_user_with_username(fill_database_session):
	user = authenticate_user(fill_database_session, "ar", "ar12345")
	
	assert user.username == "ar"
	assert user.email == "ar@gmail.com"

def test_access_premium_user(fill_database_session):
	user = authenticate_user(fill_database_session, "ar", "ar12345")
	premium_access = only_premium_user_can_access(user)

	assert "Hello ar, welcome to your premium space" == premium_access

def test_not_access_basic_user(fill_database_session):
	user = authenticate_user(fill_database_session, "normal", "12345")
	with pytest.raises(HTTPException) as exc_info:
		get_premium_user(user)

	assert exc_info.value.status_code == 401
	assert "User not authorized" in str(exc_info.value.detail)