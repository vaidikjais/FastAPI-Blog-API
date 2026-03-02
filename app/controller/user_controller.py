from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.service.user_service import UserService
from app.schema.user_schema import ShowUser, UserCreate
from app.database import get_db

router = APIRouter(prefix="/users", tags=["user"])

def service_dep(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)

@router.post("", response_model=ShowUser, status_code=status.HTTP_201_CREATED, tags=["user"])
def create_user(payload: UserCreate, svc: UserService = Depends(service_dep)):
    new_user = svc.create_user(payload)
    return new_user

@router.get("/{user_id}", response_model=ShowUser)
def get_user(user_id: int, svc: UserService = Depends(service_dep)):
    user = svc.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")
    return user
