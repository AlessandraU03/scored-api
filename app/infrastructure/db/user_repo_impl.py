from typing import Optional
from sqlalchemy.orm import Session
from app.domain.entities.user import User
from app.domain.ports.user_repository import IUserRepository
from app.infrastructure.db.models import UserModel
from app.infrastructure.db.mappers import to_user

class MySQLUserRepository(IUserRepository):
    def __init__(self, db: Session):
        self.db = db

    def save(self, user: User) -> User:
        m = UserModel(username=user.username, email=user.email, hashed_password=user.hashed_password)
        self.db.add(m)
        self.db.commit()
        self.db.refresh(m)
        return to_user(m)

    def find_by_id(self, user_id: int) -> Optional[User]:
        m = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        return to_user(m) if m else None

    def find_by_email(self, email: str) -> Optional[User]:
        m = self.db.query(UserModel).filter(UserModel.email == email).first()
        return to_user(m) if m else None

    def find_by_username(self, username: str) -> Optional[User]:
        m = self.db.query(UserModel).filter(UserModel.username == username).first()
        return to_user(m) if m else None
