from fastapi import APIRouter, Depends, HTTPException
from app.modules.user.service import (
    get_user_by_email, create_user, get_all_users, get_user_info,
    update_a_user
)
from app.modules.user.schemas import UserCreate, UserResponse, UserUpdate
from app.core.dependencies import get_db
from sqlalchemy.orm import Session
from typing import List
from app.shared.response import APIResponse
from app.core.dependencies import get_current_user_id

router = APIRouter(prefix="/user", tags=["User"])



@router.get("/", response_model = APIResponse[List[UserResponse]])
def get_users(db: Session = Depends(get_db), user_id:int = Depends(get_current_user_id)):
    users = get_all_users(db)
    return APIResponse(
        data = users
    )

@router.post("/", response_model = APIResponse[UserResponse])
def create_new_user(payload: UserCreate, db: Session = Depends(get_db)):

    existing_user = get_user_by_email(db, payload.email)

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    user = create_user(db, payload)
    return APIResponse(
        message="User created successfully",
        data = user
    )

@router.patch("/{user_id}", response_model = APIResponse[UserResponse])
def update_user(user_id: int, payload: UserUpdate, db:Session = Depends(get_db), current_user:int = Depends(get_current_user_id)):
    existing_user = get_user_info(db, user_id)
    if not existing_user:
        raise HTTPException(status_code=400, detail="User does not exist")

    user = update_a_user(db, existing_user, payload)
    return APIResponse(
         message="User updated successfully",
         data = user
    )

@router.delete("/{user_id}")
def delete(user_id: int, db:Session=Depends(get_db), current_user: int = Depends(get_current_user_id)):
    existing_user = get_user_info(db, user_id)
    if not existing_user:
            raise HTTPException(status_code=404, detail="User does not exist")
    db.delete(existing_user)
    db.commit()
    return APIResponse(
        success=True, message = f"User {user_id} deleted successfully"
    )
    

    

@router.get("/profile", response_model=APIResponse[UserResponse])
def get_logged_in_user_info(user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    user = get_user_info(db, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return APIResponse(
        success=True,
        message="Logged in User info",
        data = user
    )


