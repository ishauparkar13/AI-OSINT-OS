from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.features.auth.email_verification import (
    verify_email_token,
    generate_password_reset_token,
    reset_password
)
from app.features.auth.schemas import (
    UserRegisterRequest,
    UserLoginRequest,
    UserResponse,
    ForgotPasswordRequest,
    ResetPasswordRequest
)
from app.features.auth.service import (
    register_user,
    login_user
)
from app.core.security.jwt import get_current_user
from app.models.user import User


router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201
)
def register(
    user_data: UserRegisterRequest,
    db: Session = Depends(get_db)
):
    try:
        return register_user(db, user_data)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@router.post("/login")
def login(
    login_data: UserLoginRequest,
    db: Session = Depends(get_db)
):
    try:
        access_token = login_user(
            db,
            login_data.email,
            login_data.password
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    except ValueError as error:
        raise HTTPException(
            status_code=401,
            detail=str(error)
        )


@router.get(
    "/me",
    response_model=UserResponse
)
def get_me(
    current_user: User = Depends(get_current_user)
):
    return current_user

@router.get(
    "/verify-email",
    response_model=UserResponse
)
def verify_email(
    token: str,
    db: Session = Depends(get_db)
):
    return verify_email_token(db, token)

@router.post("/forgot-password")
def forgot_password(
    request: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):
    token = generate_password_reset_token(
        db,
        request.email
    )

    return {
        "message": "If the email exists, a password reset request has been created.",
        "reset_token": token
    }

@router.post("/reset-password")
def reset_password_route(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    return reset_password(
        db,
        request.token,
        request.new_password
    )s