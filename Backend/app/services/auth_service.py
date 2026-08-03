import secrets
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
    verify_token_type,
    hash_refresh_token,
)
# app/services/auth_service.py — add
from app.core.redis import redis_client  # your redis connection
from app.models.user import User, UserRole
from app.repositories.user_repository import UserRepository
from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
)
from app.services.email_service import EmailService
import random
from uuid import UUID
class AuthService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def send_otp(
        self,
        name: str,
        email: str,
    ) -> None:

        if self.repo.get_by_email(email):
            raise ValueError("Email already registered")
        
        otp = str(secrets.randbelow(900000) + 100000)

        redis_client.setex(
            f"otp:{email}",
            600,
            otp,
        )

        await EmailService.send_otp_email(
            email=email,
            name=name,
            otp=otp,
        )

    def verify_otp(self, email: str, otp: str) -> None:
        stored = redis_client.get(f"otp:{email}")
        if stored is None:
            raise ValueError("Invalid or expired OTP")

        if isinstance(stored, bytes):
            stored = stored.decode()

        if stored != otp:
            raise ValueError("Invalid or expired OTP")

        redis_client.setex(
            f"otp_verified:{email}",
            600,
            "true",
        )
    
    # -------------------------
    # Register
    # -------------------------
    def register(self, data: RegisterRequest) -> User:

        if not redis_client.get(f"otp_verified:{data.email}"):
            raise ValueError("Email not verified")

        existing_user = self.repo.get_by_email(data.email)

        if existing_user:
            raise ValueError("Email already registered")

        user = User(
            name=data.name,
            email=data.email,
            phone=data.phone,
            dob=data.dob,
            password_hash=hash_password(data.password),
            role=data.role,
        )

        created_user = self.repo.create(user)
        redis_client.delete(f"otp:{data.email}")
        redis_client.delete(f"otp_verified:{data.email}")

        return created_user

    # -------------------------
    # Login
    # -------------------------
    def login(self, data: LoginRequest) -> TokenResponse:
        user = self.repo.get_by_email(data.email)
        if not user:
            raise ValueError("Invalid email or password")

        if not verify_password(data.password, user.password_hash):
            raise ValueError("Invalid email or password")

        access_token = create_access_token(str(user.id))
        refresh_token = create_refresh_token(str(user.id))

        self.repo.update_refresh_token(
            user=user,
            refresh_token_hash=hash_refresh_token(refresh_token),
        )

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )


    # -------------------------
    # Refresh Tokens
    # -------------------------
    def refresh_tokens(self, refresh_token: str) -> TokenResponse:

        payload = decode_token(refresh_token)
        verify_token_type(payload, "refresh")

        try:
            user_id = UUID(payload["sub"])
        except (KeyError, ValueError):
            raise ValueError("Invalid refresh token")

        user = self.repo.get_by_id(user_id)

        if user is None:
            raise ValueError("User not found")

        if user.refresh_token_hash is None:
            raise ValueError("Refresh token revoked")

        incoming_hash = hash_refresh_token(refresh_token)

        if incoming_hash != user.refresh_token_hash:
            raise ValueError("Invalid refresh token")

        new_access = create_access_token(str(user.id))
        new_refresh = create_refresh_token(str(user.id))

        self.repo.update_refresh_token(
            user=user,
            refresh_token_hash=hash_refresh_token(new_refresh),
        )

        return TokenResponse(
            access_token=new_access,
            refresh_token=new_refresh,
        )


    # -------------------------
    # Logout
    # -------------------------
    def logout(self, user: User) -> None:
        self.repo.clear_refresh_token(user)