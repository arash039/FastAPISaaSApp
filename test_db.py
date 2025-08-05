from operations import add_user, get_user
from models import User, Role

def test_add_user_into_the_database(session):
	user = add_user(
		session= session,
		username= "chaikar",
		password= "chaikar12345",
		email= "chaikar@gmail.com",
		role= Role.premium
	)
	assert (
		session.query(User)
		.filter(User.id == user.id)
		.first()
		== user
	)

def test_get_user_by_username(fill_database_session):
	user = get_user(fill_database_session, "ar")

	assert user.username == "ar"
	assert user.email == "ar@gmail.com"