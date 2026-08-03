from datetime import date
from uuid import UUID
from app.models.user import UserRole
from pydantic import BaseModel, ConfigDict, EmailStr, Field


# -----------------------------
# Register
# -----------------------------
class RegisterRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=15)
    dob: date
    role: UserRole
    password: str = Field(..., min_length=8, max_length=128)


# -----------------------------
# Login
# -----------------------------
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# -----------------------------
# Token Response
# -----------------------------
class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


# -----------------------------
# User Response
# -----------------------------
class UserResponse(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    phone: str
    dob: date
    role: str

    model_config = ConfigDict(from_attributes=True)


# -----------------------------
# Refresh Token
# -----------------------------
class RefreshTokenRequest(BaseModel):
    refresh_token: str


# -----------------------------
# Generic Message
# -----------------------------
class MessageResponse(BaseModel):
    message: str

# app/schemas/auth.py — add
class SendOtpRequest(BaseModel):
    name: str
    email: EmailStr

class VerifyOtpRequest(BaseModel):
    email: EmailStr
    otp: str