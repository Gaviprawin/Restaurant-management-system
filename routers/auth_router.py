from fastapi import APIRouter,Depends,HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database import SessionLocal
from models.user_model import User
from schemas.user_schema import UserRegister
from utils.security import hash_password,verify_password,create_access_token

from utils.auth import get_current_user
from fastapi import Depends



router = APIRouter(tags=["Authentication"])


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.post("/register")
def register(
    data:UserRegister,
    db:Session = Depends(get_db)
):

    check = db.query(User).filter(
        User.email == data.email
    ).first()

    if check:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    user = User(
        username=data.username,
        email=data.email,
        password=hash_password(data.password),
        role_id=data.role_id
    )

    db.add(user)
    db.commit()

    return {
        "message":"Registered"
    }


@router.post("/login")
def login(
    data:OAuth2PasswordRequestForm = Depends(),
    db:Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == data.username
    ).first()

    if not user:

        raise HTTPException(
            status_code=400,
            detail="User not found"
        )

    if not verify_password(
        data.password,
        user.password
    ):

        raise HTTPException(
            status_code=400,
            detail="Wrong Password"
        )

    token = create_access_token(
        {"user_id":user.id}
    )

    return {
        "access_token":token,
        "token_type":"bearer"
    }

@router.get("/profile")
def profile(
    user_id: int = Depends(get_current_user)
):
    return {
        "message": "Authorized user",
        "user_id": user_id
    }