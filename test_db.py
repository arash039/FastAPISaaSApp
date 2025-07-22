from operations import add_user
from models import User

def test_add_user_into_the_database(session):
	user = add_user(
		session= session,
		username= "chaikar",
		password= "chaikar12345",
		email= "chaikar@gmail.com"
	)
	assert (
		session.query(User)
		.filter(User.id == user.id)
		.first()
		== user
	)