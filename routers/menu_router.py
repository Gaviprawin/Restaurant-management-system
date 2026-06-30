from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.menu_model import MenuItem
from schemas.menu_schema import MenuCreate,MenuUpdate
from utils.manager_admin import manager_or_admin


router = APIRouter(
    tags=["Menu Management"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ADD MENU ITEM

@router.post("/add-menu-item")
def add_menu(
    data:MenuCreate,
    db:Session = Depends(get_db),
    user = Depends(manager_or_admin)
):

    item = MenuItem(
        name=data.name,
        price=data.price,
        category_id=data.category_id,
        image=data.image
    )

    db.add(item)
    db.commit()

    return {
        "message":"Menu Item Added"
    }


# GET MENU

@router.get("/get-menu")
def get_menu(
    db:Session = Depends(get_db)
):

    return db.query(MenuItem).all()


# UPDATE MENU

@router.put("/update-menu/{menu_id}")
def update_menu(
    menu_id:int,
    data:MenuUpdate,
    db:Session = Depends(get_db),
    user = Depends(manager_or_admin)
):

    item = db.query(MenuItem).filter(
        MenuItem.id == menu_id
    ).first()

    if not item:

        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    item.name = data.name
    item.price = data.price
    item.category_id = data.category_id
    item.image = data.image

    db.commit()

    return {
        "message":"Menu Updated"
    }


# DELETE MENU

@router.delete("/delete-menu/{menu_id}")
def delete_menu(
    menu_id:int,
    db:Session = Depends(get_db),
    user = Depends(manager_or_admin)
):

    item = db.query(MenuItem).filter(
        MenuItem.id == menu_id
    ).first()

    if not item:

        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    db.delete(item)
    db.commit()

    return {
        "message":"Menu Deleted"
    }