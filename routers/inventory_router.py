from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.inventory_model import Inventory
from schemas.inventory_schema import (
    InventoryCreate,
    StockIn,
    StockOut
)

router = APIRouter(
    tags=["Inventory Management"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ADD INGREDIENT

@router.post("/add-ingredient")
def add_ingredient(
    data:InventoryCreate,
    db:Session = Depends(get_db)
):

    check = db.query(Inventory).filter(
        Inventory.ingredient_name == data.ingredient_name
    ).first()

    if check:

        raise HTTPException(
            status_code=400,
            detail="Ingredient exists"
        )

    item = Inventory(
        ingredient_name=data.ingredient_name,
        quantity=data.quantity,
        unit=data.unit
    )

    db.add(item)
    db.commit()

    return {
        "message":"Ingredient Added"
    }


# GET INVENTORY

@router.get("/get-inventory")
def get_inventory(
    db:Session = Depends(get_db)
):

    return db.query(Inventory).all()


# STOCK IN

@router.put("/stock-in/{item_id}")
def stock_in(
    item_id:int,
    data:StockIn,
    db:Session = Depends(get_db)
):

    item = db.query(Inventory).filter(
        Inventory.id == item_id
    ).first()

    if not item:

        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    item.quantity += data.quantity

    db.commit()

    return {
        "message":"Stock Added"
    }


# STOCK OUT

@router.put("/stock-out/{item_id}")
def stock_out(
    item_id:int,
    data:StockOut,
    db:Session = Depends(get_db)
):

    item = db.query(Inventory).filter(
        Inventory.id == item_id
    ).first()

    if not item:

        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    if item.quantity < data.quantity:

        raise HTTPException(
            status_code=400,
            detail="Not enough stock"
        )

    item.quantity -= data.quantity

    db.commit()

    return {
        "message":"Stock Reduced"
    }


# LOW STOCK ALERT

@router.get("/low-stock")
def low_stock(
    db:Session = Depends(get_db)
):

    items = db.query(Inventory).filter(
        Inventory.quantity < 10
    ).all()

    return items


# DELETE ITEM

@router.delete("/delete-item/{item_id}")
def delete_item(
    item_id:int,
    db:Session = Depends(get_db)
):

    item = db.query(Inventory).filter(
        Inventory.id == item_id
    ).first()

    if not item:

        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    db.delete(item)
    db.commit()

    return {
        "message":"Item Deleted"
    }