from app.modules.user.service import get_user_by_email
from app.core.security import (
    create_access_token, create_refresh_token, decode_token, verify_password
)
from sqlalchemy.orm import Session

def login_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)

    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    
    return {
        "access_token": create_access_token(
            user.id
        ),
        "refresh_token": create_refresh_token(
            user.id
        ),
        "token_type": "bearer"
    }