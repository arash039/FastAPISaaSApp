from fastapi import APIRouter, Depends, Response, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from db_connection import get_session
from operations import get_user
from security import authenticate_user, create_access_token
from rbac import get_current_user
from responses import UserCreateResponse
import secrets

router = APIRouter()

@router.post("/login")
async def login(
    response: Response,
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session)
):
    user = authenticate_user(session, form_data.username, form_data.password)
    
    if not user:
          raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid credentials"
            )
    session_token = secrets.token_urlsafe(32)
    response.set_cookie(
        key="session_token",
        value=session_token,
        httponly=True,
        secure=True,
        samesite="strict",
        max_age=3600
    )
    return {"message": "User logged in successfully"}

@router.post("/logout")
async def logout(response: Response):
    response.delete_cookie(
        key="session_token",
        httponly=True,
        secure=True,
        samesite="strict"
    )
    
    return {"message": "User logged out successfully"}