from sqlalchemy.orm import Session

from app.repository.user_repository import UserRepository
from app.schema.user_schema import UserCreate
from app.model.user_model import User
from app.security import password_hash


class UserService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = UserRepository(db)

    def create_user(self, payload: UserCreate) -> User:
        hashed = password_hash.hash(payload.password)
        return self.repo.create(name=payload.name, email=payload.email, hashed_password=hashed)

    def get_user(self, user_id: int) -> User | None:
        return self.repo.get(user_id)

    def get_user_by_email(self, email: str) -> User | None:
        return self.repo.get_by_email(email)


