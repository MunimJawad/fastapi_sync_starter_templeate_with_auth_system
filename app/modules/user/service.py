from sqlalchemy.orm import Session
from app.modules.user.models import User
from app.core.security import hash_password
from app.modules.user.schemas import UserCreate, UserUpdate

def get_all_users(db: Session):
    return db.query(User).all()


def get_user_by_email(db: Session , email: str):
    return db.query(User).filter(User.email == email).first()

def get_user_info(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()    
    return user

def create_user(db: Session, payload: UserCreate):
    hashed = hash_password(payload.password)

    user = User(
        email = payload.email,
        hashed_password = hashed
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user

def update_a_user(db: Session, user: User, payload: UserUpdate):
    if payload.email is not None:
        user.email = payload.email

    if payload.password is not None:
        user.hashed_password = hash_password(payload.password)

    db.commit()
    db.refresh(user)

    return user