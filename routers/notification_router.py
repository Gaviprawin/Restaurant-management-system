from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from models.notification_model import Notification
from schemas.notification_schema import NotificationCreate

router = APIRouter(
    tags=["Notifications"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ORDER CONFIRMATION

@router.post("/order-confirmation")
def order_confirmation(
    data:NotificationCreate,
    db:Session = Depends(get_db)
):

    notification = Notification(
        customer_name=data.customer_name,
        message=data.message,
        status="Order Confirmed"
    )

    db.add(notification)
    db.commit()

    return {
        "message":"Order Confirmation Sent"
    }


# ORDER READY

@router.post("/order-ready")
def order_ready(
    data:NotificationCreate,
    db:Session = Depends(get_db)
):

    notification = Notification(
        customer_name=data.customer_name,
        message=data.message,
        status="Order Ready"
    )

    db.add(notification)
    db.commit()

    return {
        "message":"Order Ready Notification Sent"
    }


# TABLE RESERVATION CONFIRMATION

@router.post("/table-reservation-confirm")
def table_reservation(
    data:NotificationCreate,
    db:Session = Depends(get_db)
):

    notification = Notification(
        customer_name=data.customer_name,
        message=data.message,
        status="Table Reserved"
    )

    db.add(notification)
    db.commit()

    return {
        "message":"Reservation Confirmed"
    }


# VIEW ALL NOTIFICATIONS

@router.get("/get-notifications")
def get_notifications(
    db:Session = Depends(get_db)
):

    return db.query(Notification).all()