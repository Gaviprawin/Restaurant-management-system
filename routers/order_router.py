from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.order_model import Order
from models.menu_model import MenuItem
from schemas.order_schema import (
    OrderCreate,
    OrderUpdate,
    OrderStatus
)

router = APIRouter(
    tags=["Order Management"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# CREATE ORDER

@router.post("/create-order")
def create_order(
    data:OrderCreate,
    db:Session = Depends(get_db)
):

    menu = db.query(MenuItem).filter(
        MenuItem.id == data.menu_id
    ).first()

    if not menu:

        raise HTTPException(
            status_code=404,
            detail="Menu Item not found"
        )

    total = menu.price * data.quantity

    order = Order(
        customer_name=data.customer_name,
        menu_id=data.menu_id,
        quantity=data.quantity,
        total_price=total,
        table_id=data.table_id
    )

    db.add(order)
    db.commit()

    return {
        "message":"Order Created"
    }


# VIEW ALL ORDERS

@router.get("/get-orders")
def get_orders(
    db:Session = Depends(get_db)
):

    return db.query(Order).all()


# VIEW SINGLE ORDER

@router.get("/order/{order_id}")
def get_single_order(
    order_id:int,
    db:Session = Depends(get_db)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order


# UPDATE ORDER

@router.put("/update-order/{order_id}")
def update_order(
    order_id:int,
    data:OrderUpdate,
    db:Session = Depends(get_db)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    menu = db.query(MenuItem).filter(
        MenuItem.id == order.menu_id
    ).first()

    order.quantity = data.quantity
    order.total_price = menu.price * data.quantity

    db.commit()

    return {
        "message":"Order Updated"
    }


# CANCEL ORDER

@router.put("/cancel-order/{order_id}")
def cancel_order(
    order_id:int,
    db:Session = Depends(get_db)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    order.status = "Cancelled"

    db.commit()

    return {
        "message":"Order Cancelled"
    }


# ORDER HISTORY

@router.get("/order-history")
def order_history(
    db:Session = Depends(get_db)
):

    return db.query(Order).all()