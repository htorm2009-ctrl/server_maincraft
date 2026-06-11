from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Optional

from passlib.context import CryptContext
from jose import jwt

from minecraft_shop.database.db import SessionLocal
from minecraft_shop.database.models import UserProfile, RefreshToken
from minecraft_shop.database.schema import UserProfileInputSchema, UserLoginShema
from minecraft_shop.config import (
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_LIFETIME,
    REFRESH_TOKEN_LIFETIME
)

auth_router = APIRouter(prefix="/auth", tags=["Auth"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()

    expire = datetime.utcnow() + (
        expires_delta or timedelta(minutes=ACCESS_TOKEN_LIFETIME)
    )

    to_encode.update({"exp": expire, "type": "access"})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def create_refresh_token(data: dict):
    expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_LIFETIME)

    to_encode = data.copy()
    to_encode.update({"exp": expire, "type": "refresh"})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)



@auth_router.post("/register")
def register(user: UserProfileInputSchema, db: Session = Depends(get_db)):

    exists = db.query(UserProfile).filter(
        (UserProfile.user_name == user.user_name) |
        (UserProfile.email == user.email)
    ).first()

    if exists:
        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )

    new_user = UserProfile(
        first_name=user.first_name,
        last_name=user.last_name,
        user_name=user.user_name,
        email=user.email,
        minecraft_nick=user.user_name,
        age=user.age,
        phone_number=user.phone_number,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "Player registered successfully"
    }



@auth_router.post("/login")
def login(user: UserLoginShema, db: Session = Depends(get_db)):

    db_user = db.query(UserProfile).filter(
        UserProfile.user_name == user.user_name
    ).first()

    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    access_token = create_access_token(
        data={"sub": db_user.user_name}
    )

    refresh_token = create_refresh_token(
        data={"sub": db_user.user_name}
    )

    db.add(
        RefreshToken(
            user_id=db_user.id,
            token=refresh_token
        )
    )

    db.commit()

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }



@auth_router.post("/logout")
def logout(refresh_token: str, db: Session = Depends(get_db)):

    token = db.query(RefreshToken).filter(
        RefreshToken.token == refresh_token
    ).first()

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token"
        )

    db.delete(token)
    db.commit()

    return {"message": "Logged out successfully"}



@auth_router.post("/refresh")
def refresh(refresh_token: str, db: Session = Depends(get_db)):

    token = db.query(RefreshToken).filter(
        RefreshToken.token == refresh_token
    ).first()

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token"
        )

    new_access_token = create_access_token(
        data={"sub": token.user_id}
    )

    return {
        "access_token": new_access_token,
        "token_type": "bearer"
    }