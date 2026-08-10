from datetime import datetime, timezone

from fastapi import HTTPException
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.config.settings import settings
from app.core.security.jwt import create_email_verification_token
from app.models.user import User

from app.core.security.jwt import create_password_reset_token
from app.features.auth.service import hash_password

def generate_verification_token(user: User) -> str:
    return create_email_verification_token(user.id)


def verify_email_token(
    db: Session,
    token: str
):
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )

        if payload.get("purpose") != "email_verification":
            raise HTTPException(
                status_code=400,
                detail="Invalid verification token"
            )

        user_id = payload.get("sub")

        if user_id is None:
            raise HTTPException(
                status_code=400,
                detail="Invalid verification token"
            )

    except JWTError:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired verification token"
        )

    user = (
        db.query(User)
        .filter(User.id == int(user_id))
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.is_verified = True

    db.commit()
    db.refresh(user)

    return user

def generate_password_reset_token(
    db: Session,
    email: str
):
    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if not user:
        return None

    return create_password_reset_token(user.id)

def reset_password(
    db: Session,
    token: str,
    new_password: str
):
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )

        if payload.get("purpose") != "password_reset":
            raise HTTPException(
                status_code=400,
                detail="Invalid password reset token"
            )

        user_id = payload.get("sub")

        if user_id is None:
            raise HTTPException(
                status_code=400,
                detail="Invalid password reset token"
            )

    except JWTError:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired password reset token"
        )

    user = (
        db.query(User)
        .filter(User.id == int(user_id))
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.password = hash_password(new_password)

    db.commit()
    db.refresh(user)

    return user