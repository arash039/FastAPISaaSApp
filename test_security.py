from security import authenticate_user

def test_authenticate_user_with_username(fill_database_session):
	user = authenticate_user(fill_database_session, "ar", "ar12345")
	
	assert user.username == "ar"
	assert user.email == "ar@gmail.com"