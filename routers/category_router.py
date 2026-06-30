from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.category_model import Category
from schemas.category_schema import CategoryCreate
from utils.manager_admin import manager_or_admin


router = APIRouter(
    tags=["Category Management"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@router.post("/add-category")
def add_category(
    data:CategoryCreate,
    db:Session = Depends(get_db),
    user = Depends(manager_or_admin)
):

    check = db.query(Category).filter(
        Category.name == data.name
    ).first()

    if check:

        raise HTTPException(
            status_code=400,
            detail="Category exists"
        )

    category = Category(
        name=data.name
    )

    db.add(category)
    db.commit()

    return {
        "message":"Category Added"
    }


@router.get("/get-categories")
def get_categories(
    db:Session = Depends(get_db)
):

    return db.query(Category).all()