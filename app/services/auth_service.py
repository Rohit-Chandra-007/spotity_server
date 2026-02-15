from fastapi import HTTPException, status

from app.core.security import create_access_token, password_hash, password_matches
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserRead


class AuthService:
    def __init__(self, user_repository: UserRepository) -> None:
        self.user_repository = user_repository

    def create_user(self, *, name: str, email: str, password: str):
        existing = self.user_repository.get_by_email(email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )
        return self.user_repository.create(
            name=name,
            email=email,
            password_hash=password_hash(password),
        )

    def login_user(self, *, email: str, password: str) -> dict:
        existing_user = self.user_repository.get_by_email(email)
        if not existing_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User with this email does not exist!",
            )

        if not password_matches(password, existing_user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect password!",
            )

        token = create_access_token(str(existing_user.id))
        user_data = UserRead.model_validate(existing_user).model_dump()
        return {"token": token, "user": user_data}

    def get_current_user(self, *, user_id: str):
        current_user = self.user_repository.get_by_id(user_id)
        if not current_user:
            raise HTTPException(status_code=404, detail="User not found")
        return current_user
