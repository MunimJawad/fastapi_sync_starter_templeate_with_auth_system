from sqlalchemy.orm import Session
from app.modules.user.models import User
from app.core.security import hash_password
from app.modules.user.schemas import UserCreate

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