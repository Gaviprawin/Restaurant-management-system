from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.role_model import Role
from schemas.role_schema import RoleCreate
from utils.admin import admin_only


router = APIRouter(tags=["Role Management"])


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# Create Role (Admin only)

@router.post("/add-role")
def add_role(
    data:RoleCreate,
    db:Session = Depends(get_db),
    user = Depends(admin_only)
):

    check = db.query(Role).filter(
        Role.name == data.name
    ).first()

    if check:

        raise HTTPException(
            status_code=400,
            detail="Role already exists"
        )

    role = Role(
        name=data.name
    )

    db.add(role)
    db.commit()

    return {
        "message":"Role Added"
    }


# View roles

@router.get("/get-roles")
def get_roles(
    db:Session = Depends(get_db)
):

    data = db.query(Role).all()

    return data