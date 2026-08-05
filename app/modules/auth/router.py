from fastapi import Depends, APIRouter, HTTPException
from sqlalchemy.orm import Session
from app.core.dependencies import get_db
from .schemas import (LoginRequest, TokenResponse, RefreshTokenRequest)
from app.modules.auth.service import login_user, refresh_access_token
from app.shared.response import APIResponse, APIError
from app.core.dependencies import get_current_user_id

router = APIRouter(
    prefix='/auth',
    tags=["Authentication"]
)

#store refresh token in a db table,
#  refactor old codes, and 
# understand the whole auth system that created

@router.post("/login", response_model=APIResponse[TokenResponse])
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    
    token_data = login_user(db, email=payload.email, password=payload.password)

    if not token_data:
        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )
    
    return APIResponse(
        message="Login successful",
        data= token_data
    )

@router.post("/refresh", response_model=APIResponse[TokenResponse])
def refresh_token(
    payload: RefreshTokenRequest,
    db: Session = Depends(get_db)
):
    token_data = refresh_access_token(db, payload.refresh_token)

    if not token_data:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")

    return APIResponse(
        success=True,
        message="Token refreshed successfully",
        data = token_data 
    )



@router.get("/me")
def get_profile(user_id: int = Depends(get_current_user_id)):
    return {
        "message": "Protected route",
        "user_id": user_id
    }

