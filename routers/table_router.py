from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.table_model import Table
from schemas.table_schema import (
    TableCreate,
    TableUpdate,
    ReserveTable
)

from utils.manager_admin import manager_or_admin


router = APIRouter(
    tags=["Table Management"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ADD TABLE

@router.post("/add-table")
def add_table(
    data:TableCreate,
    db:Session = Depends(get_db),
    user = Depends(manager_or_admin)
):

    check = db.query(Table).filter(
        Table.table_number == data.table_number
    ).first()

    if check:

        raise HTTPException(
            status_code=400,
            detail="Table already exists"
        )

    table = Table(
        table_number=data.table_number,
        capacity=data.capacity,
        restaurant_id=data.restaurant_id
    )

    db.add(table)
    db.commit()

    return {
        "message":"Table Added"
    }


# GET TABLES

@router.get("/get-tables")
def get_tables(
    db:Session = Depends(get_db)
):

    data = db.query(Table).all()

    return data


# UPDATE TABLE

@router.put("/update-table/{table_id}")
def update_table(
    table_id:int,
    data:TableUpdate,
    db:Session = Depends(get_db),
    user = Depends(manager_or_admin)
):

    table = db.query(Table).filter(
        Table.id == table_id
    ).first()

    if not table:

        raise HTTPException(
            status_code=404,
            detail="Table not found"
        )

    table.capacity = data.capacity
    table.status = data.status

    db.commit()

    return {
        "message":"Table Updated"
    }


# DELETE TABLE

@router.delete("/delete-table/{table_id}")
def delete_table(
    table_id:int,
    db:Session = Depends(get_db),
    user = Depends(manager_or_admin)
):

    table = db.query(Table).filter(
        Table.id == table_id
    ).first()

    if not table:

        raise HTTPException(
            status_code=404,
            detail="Table not found"
        )

    db.delete(table)
    db.commit()

    return {
        "message":"Table Deleted"
    }


# VIEW STATUS

@router.get("/table-status/{table_id}")
def table_status(
    table_id:int,
    db:Session = Depends(get_db)
):

    table = db.query(Table).filter(
        Table.id == table_id
    ).first()

    if not table:

        raise HTTPException(
            status_code=404,
            detail="Table not found"
        )

    return {
        "table_number":table.table_number,
        "status":table.status
    }


# RESERVE TABLE

@router.put("/reserve-table/{table_id}")
def reserve_table(
    table_id:int,
    db:Session = Depends(get_db)
):

    table = db.query(Table).filter(
        Table.id == table_id
    ).first()

    if not table:

        raise HTTPException(
            status_code=404,
            detail="Table not found"
        )

    if table.status != "Available":

        raise HTTPException(
            status_code=400,
            detail="Table not available"
        )

    table.status = "Reserved"

    db.commit()

    return {
        "message":"Table Reserved"
    }