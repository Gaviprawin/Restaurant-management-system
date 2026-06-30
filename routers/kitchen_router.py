from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.order_model import Order
from schemas.kitchen_schema import KitchenStatusUpdate

router = APIRouter(
    tags=["Kitchen Management"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# 1 VIEW PENDING ORDERS

@router.get("/pending-orders")
def pending_orders(
    db:Session = Depends(get_db)
):

    orders = db.query(Order).filter(
        Order.status == "Pending"
    ).all()

    return orders


# 2 UPDATE ORDER STATUS

@router.put("/update-order-status/{order_id}")
def update_order_status(
    order_id:int,
    data:KitchenStatusUpdate,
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

    order.status = data.status

    db.commit()

    return {
        "message":"Order Status Updated"
    }


# 3 READY FOR DELIVERY

@router.put("/ready-for-delivery/{order_id}")
def ready_for_delivery(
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

    order.status = "Ready"

    db.commit()

    return {
        "message":"Order Ready For Delivery"
    }


# 4 COMPLETED ORDERS

@router.put("/complete-order/{order_id}")
def complete_order(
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

    order.status = "Completed"

    db.commit()

    return {
        "message":"Order Completed"
    }


# 5 VIEW COMPLETED ORDERS

@router.get("/completed-orders")
def completed_orders(
    db:Session = Depends(get_db)
):

    orders = db.query(Order).filter(
        Order.status == "Completed"
    ).all()

    return orders