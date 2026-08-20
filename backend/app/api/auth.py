from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.api.deps import get_current_user
from app.core.security import create_access_token
from app.db.session import get_db
from app.models import User
from app.schemas.auth import Token, UserCreate, UserRead
from app.services.users import UserAlreadyExists, authenticate_user, create_user

router = APIRouter(prefix="/auth", tags=["auth"])

def to_user_read(user: User) -> UserRead:
    return UserRead(id=user.id, email=user.email, full_name=user.profile.full_name if user.profile else None, is_active=user.is_active)

@router.post("/register", response_model=UserRead, status_code=201)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    try:
        return to_user_read(create_user(db, payload.email, payload.password, payload.full_name))
    except UserAlreadyExists as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc

@router.post("/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form.username, form.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect email or password")
    return Token(access_token=create_access_token(user.id))

@router.get("/me", response_model=UserRead)
def me(current_user: User = Depends(get_current_user)):
    return to_user_read(current_user)
