from typing import Annotated
from uuid import UUID

from fastapi import Cookie, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import decode_token, verify_token_type
from app.db.session import get_db
from app.models.user import User, UserRole
from app.repositories.user_repository import UserRepository


def get_current_user(
    access_token: str | None = Cookie(default=None),
    db: Session = Depends(get_db),
) -> User:

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
    )

    if access_token is None:
        raise credentials_exception

    try:
        payload = decode_token(access_token)
        verify_token_type(payload, "access")
        user_id = UUID(payload["sub"])

    except (ValueError, KeyError):
        raise credentials_exception

    repo = UserRepository(db)

    user = repo.get_by_id(user_id)

    if user is None:
        raise credentials_exception

    return user


def require_role(*allowed_roles: UserRole):

    def role_checker(
        current_user: Annotated[
            User,
            Depends(get_current_user),
        ],
    ) -> User:

        if current_user.role not in allowed_roles:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You don't have permission to access this resource",
            )

        return current_user

    return role_checker