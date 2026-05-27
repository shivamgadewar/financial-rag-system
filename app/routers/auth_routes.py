from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import User
from app.utils.security import hash_password
from app.schemas import UserRegister,UserLogin
from app.utils.security import (
    hash_password,
    verify_password
)

from app.auth import create_access_token

router = APIRouter(
     tags=["Authentication"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/auth/register")
def register(
    username: str,
    email: str,
    password: str,
    db: Session = Depends(get_db)
):

    hashed = hash_password(password)

    user = User(
        username=username,
        email=email,
        password=hashed
    )

    db.add(user)
    db.commit()

    return {"message": "User Registered"}

@router.post("/auth/login")
def login(
    data: UserLogin,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        return {
            "error": "Invalid Email"
        }

    valid_password = verify_password(
        data.password,
        user.password
    )

    if not valid_password:
        return {
            "error": "Invalid Password"
        }

    token = create_access_token(
        {"sub": user.email}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }