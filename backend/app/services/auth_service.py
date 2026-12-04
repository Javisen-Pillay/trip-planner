from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginRequest, TokenResponse
from app.schemas.user import UserCreate, UserResponse

DUMMY_HASH = hash_password("dummy-password-for-timing-protection")


class AuthService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def register(self, data: UserCreate) -> UserResponse:
        email = data.email.strip().lower()

        if self.repository.get_by_email(email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )

        user = User(
            full_name=data.full_name.strip(),
            email=email,
            hashed_password=hash_password(data.password),
            is_active=True,
            role="user",
        )

        try:
            saved_user = self.repository.create(user)

        except IntegrityError:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            ) from None

        return UserResponse.model_validate(saved_user)

    def login(self, data: LoginRequest) -> TokenResponse:
        user = self.repository.get_by_email(data.email)

        stored_hash = user.hashed_password if user else DUMMY_HASH

        valid_password = verify_password(
            data.password,
            stored_hash,
        )

        if not user or not valid_password or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        return TokenResponse(
            access_token=create_access_token(user.id),
            user=UserResponse.model_validate(user),
        )
