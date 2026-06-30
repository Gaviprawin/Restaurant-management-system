from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from models.audit_log_model import AuditLog
from schemas.audit_log_schema import AuditLogCreate

router = APIRouter(
    tags=["Audit Logs"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# TRACK LOGIN

@router.post("/track-login")
def track_login(
    data:AuditLogCreate,
    db:Session = Depends(get_db)
):

    log = AuditLog(
        action="Login",
        performed_by=data.performed_by,
        details=data.details
    )

    db.add(log)
    db.commit()

    return {
        "message":"Login Activity Logged"
    }


# ORDER UPDATE LOG

@router.post("/order-update-log")
def order_update(
    data:AuditLogCreate,
    db:Session = Depends(get_db)
):

    log = AuditLog(
        action="Order Update",
        performed_by=data.performed_by,
        details=data.details
    )

    db.add(log)
    db.commit()

    return {
        "message":"Order Update Logged"
    }


# MENU CHANGE LOG

@router.post("/menu-change-log")
def menu_change(
    data:AuditLogCreate,
    db:Session = Depends(get_db)
):

    log = AuditLog(
        action="Menu Change",
        performed_by=data.performed_by,
        details=data.details
    )

    db.add(log)
    db.commit()

    return {
        "message":"Menu Change Logged"
    }


# BILLING ACTIVITY LOG

@router.post("/billing-log")
def billing_log(
    data:AuditLogCreate,
    db:Session = Depends(get_db)
):

    log = AuditLog(
        action="Billing Activity",
        performed_by=data.performed_by,
        details=data.details
    )

    db.add(log)
    db.commit()

    return {
        "message":"Billing Activity Logged"
    }


# VIEW ALL LOGS

@router.get("/get-audit-logs")
def get_logs(
    db:Session = Depends(get_db)
):

    return db.query(AuditLog).all()