from sqlalchemy.orm import Session
from app.core.security import hash_password, verify_password
from app.models import User, UserPreference, UserProfile

class UserAlreadyExists(ValueError):
    pass

def create_user(db: Session, email: str, password: str, full_name: str | None = None) -> User:
    if db.query(User).filter(User.email == email.lower()).first():
        raise UserAlreadyExists("Email is already registered")
    user = User(email=email.lower(), hashed_password=hash_password(password))
    user.profile = UserProfile(full_name=full_name)
    db.add(user)
    db.flush()
    db.add(UserPreference(user_id=user.id))
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, email: str, password: str) -> User | None:
    user = db.query(User).filter(User.email == email.lower()).first()
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user
