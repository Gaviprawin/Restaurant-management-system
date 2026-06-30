from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.billing_model import Billing
from models.order_model import Order

from schemas.billing_schema import (
    BillingCreate,
    TaxUpdate,
    DiscountUpdate,
    PaymentUpdate
)

router = APIRouter(
    tags=["Billing Management"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# GENERATE BILL

@router.post("/generate-bill")
def generate_bill(
    data:BillingCreate,
    db:Session = Depends(get_db)
):

    order = db.query(Order).filter(
        Order.id == data.order_id
    ).first()

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    bill = Billing(
        order_id=data.order_id,
        subtotal=order.total_price,
        final_amount=order.total_price
    )

    db.add(bill)
    db.commit()

    return {
        "message":"Bill Generated"
    }


# APPLY TAX

@router.put("/apply-tax/{bill_id}")
def apply_tax(
    bill_id:int,
    data:TaxUpdate,
    db:Session = Depends(get_db)
):

    bill = db.query(Billing).filter(
        Billing.id == bill_id
    ).first()

    if not bill:

        raise HTTPException(
            status_code=404,
            detail="Bill not found"
        )

    bill.tax = data.tax

    bill.final_amount = (
        bill.subtotal + bill.tax - bill.discount
    )

    db.commit()

    return {
        "message":"Tax Applied"
    }


# APPLY DISCOUNT

@router.put("/apply-discount/{bill_id}")
def apply_discount(
    bill_id:int,
    data:DiscountUpdate,
    db:Session = Depends(get_db)
):

    bill = db.query(Billing).filter(
        Billing.id == bill_id
    ).first()

    if not bill:

        raise HTTPException(
            status_code=404,
            detail="Bill not found"
        )

    bill.discount = data.discount

    bill.final_amount = (
        bill.subtotal + bill.tax - bill.discount
    )

    db.commit()

    return {
        "message":"Discount Applied"
    }


# PAYMENT STATUS

@router.put("/payment-status/{bill_id}")
def payment_status(
    bill_id:int,
    data:PaymentUpdate,
    db:Session = Depends(get_db)
):

    bill = db.query(Billing).filter(
        Billing.id == bill_id
    ).first()

    if not bill:

        raise HTTPException(
            status_code=404,
            detail="Bill not found"
        )

    bill.payment_status = data.payment_status

    db.commit()

    return {
        "message":"Payment Updated"
    }


# VIEW BILL

@router.get("/get-bills")
def get_bills(
    db:Session = Depends(get_db)
):

    return db.query(Billing).all()