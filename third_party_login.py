import httpx
from dotenv import load_dotenv
import os
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2
from sqlalchemy.orm import Session
from models import User
from operations import get_user
from db_connection import get_session

from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

GITHUB_CLIENT_ID = os.getenv("GITHUB_CLIENT_ID")
GITHUB_CLIENT_SECRET = os.getenv("GITHUB_CLIENT_SECRET")
GITHUB_REDIRECT_URI = os.getenv("GITHUB_REDIRECT_URI")
GITHUB_AUTHORIZATION_URL = "https://github.com/login/oauth/authorize"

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