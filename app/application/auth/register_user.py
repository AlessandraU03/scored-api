from fastapi import HTTPException, status
from app.domain.entities.user import User
from app.domain.ports.user_repository import IUserRepository
from app.core.security import hash_password

class RegisterUserUseCase:
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo

    def execute(self, username: str, email: str, password: str) -> User:
        if self.user_repo.find_by_email(email):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email ya registrado.")
        if self.user_repo.find_by_username(username):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username ya en uso.")
        user = User(username=username, email=email, hashed_password=hash_password(password))
        return self.user_repo.save(user)
