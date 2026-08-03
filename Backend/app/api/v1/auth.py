from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
    Response,
    Cookie,
)
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from jose import JWTError
from app.api.deps import get_current_user
from app.models.user import User
from app.core.config import settings
from app.db.session import get_db
from app.repositories.user_repository import UserRepository
from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    UserResponse,
    MessageResponse,
    SendOtpRequest,
    VerifyOtpRequest,
)
from app.services.auth_service import AuthService
from app.api.deps import require_role
from app.models.user import UserRole

router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    data: RegisterRequest,
    db: Session = Depends(get_db),
):
    repo = UserRepository(db)
    service = AuthService(repo)

    try:
        user = service.register(data)
        return user

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.post(
    "/login",
    response_model=MessageResponse,
)
def login(
    data: LoginRequest,
    response: Response,
    db: Session = Depends(get_db),
):
    service = AuthService(UserRepository(db))

    try:

        tokens = service.login(data)

        response.set_cookie(
            key="access_token",
            value=tokens.access_token,
            httponly=True,
            secure=False,          # True in Production
            samesite="lax",
            max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        )

        response.set_cookie(
            key="refresh_token",
            value=tokens.refresh_token,
            httponly=True,
            secure=False,
            samesite="lax",
            max_age=settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60,
        )

        return MessageResponse(
            message="Login successful"
        )

    except ValueError as e:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )

@router.post(
    "/refresh",
    response_model=MessageResponse,
)
def refresh(
    response: Response,
    refresh_token: str | None = Cookie(default=None),
    db: Session = Depends(get_db),
):

    if refresh_token is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token missing",
        )

    service = AuthService(
        UserRepository(db)
    )

    try:

        tokens = service.refresh_tokens(
            refresh_token
        )

        response.set_cookie(
            key="access_token",
            value=tokens.access_token,
            httponly=True,
            secure=False,
            samesite="lax",
            max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        )

        response.set_cookie(
            key="refresh_token",
            value=tokens.refresh_token,
            httponly=True,
            secure=False,
            samesite="lax",
            max_age=settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60,
        )

        return MessageResponse(
            message="Tokens refreshed successfully"
        )

    except (ValueError, JWTError) as e:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )

@router.get(
    "/me",
    response_model=UserResponse,
)
def get_me(
    current_user: User = Depends(get_current_user),
):
    return current_user


@router.post(
    "/logout",
    response_model=MessageResponse,
)
def logout(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):

    service = AuthService(
        UserRepository(db)
    )

    service.logout(current_user)

    response = JSONResponse(
        content={
            "message": "Logged out successfully"
        }
    )

    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")

    return response

@router.get("/hr-only-data")
def hr_dashboard(
    current_user: User = Depends(require_role(UserRole.HR)),
):
    return {"message": f"Welcome HR user {current_user.name}"}

# app/api/routes/auth.py

@router.post("/send-otp", response_model=MessageResponse)
async def send_otp(
    data: SendOtpRequest,
    db: Session = Depends(get_db),
):
    service = AuthService(UserRepository(db))

    try:
        await service.send_otp(
            name=data.name,
            email=data.email,
        )

        return MessageResponse(
            message="OTP sent successfully"
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )
    
@router.post("/verify-otp", response_model=MessageResponse)
def verify_otp(data: VerifyOtpRequest, db: Session = Depends(get_db)):
    service = AuthService(UserRepository(db))
    try:
        service.verify_otp(data.email, data.otp)
        return MessageResponse(message="Email verified")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))