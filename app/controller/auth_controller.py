
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.service.user_service import UserService
from app.schema.auth_schema import Token, Login
from app.schema.user_schema import ShowUser
from app.database import get_db
from app.security import password_hash, create_access_token, oauth2_scheme, decode_access_token


router = APIRouter(prefix="/auth", tags=["auth"])

def service_dep(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)

@router.post("/login", response_model = Token, status_code=status.HTTP_200_OK, tags=["auth"])
def login(payload: Login, svc: UserService = Depends(service_dep)):
    if not payload.email or not payload.password:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid credentials")
    user = svc.get_user_by_email(payload.email)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    if not user.hashed_password:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    if not password_hash.verify(payload.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token(subject=user.email)
    return Token(access_token=token, token_type="bearer")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    svc: UserService = Depends(service_dep),
):
    subject = decode_access_token(token)  # subject is the email
    user = svc.get_user_by_email(subject)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user


@router.get("/me", response_model=ShowUser, status_code=status.HTTP_200_OK)
def read_me(current_user = Depends(get_current_user)):
    return current_user