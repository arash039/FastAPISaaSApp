GITHUB_CLIENT_ID = "Ov23li5Afzhg8v32g43a"
GITHUB_CLIENT_SECRET = "2836342c38547db6b464b42715fad23a712c8fd4"
GITHUB_REDIRECT_URI = "http://localhost:8000/github/auth/token"
GITHUB_AUTHORIZATION_URL = "https://github.com/login/oauth/authorize"

import httpx
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2
from sqlalchemy.orm import Session
from models import User
from operations import get_user
from db_connection import get_session

def resolve_github_token(
		access_token: str = Depends(OAuth2()),
		session: Session = Depends(get_session)
) -> User:
	user_response = httpx.get("https://api.github.com/user",
 headers={"Authorization": access_token},).json()
	user_name = user_response.get("login", " ")
	user = get_user(session, user_name)
	if not user:
		email = user_response.get("email", " ")
		user = get_user(session, email)
	if not user:
		raise HTTPException(
			status_code=403, detail="Token not valid"
		)
	return user