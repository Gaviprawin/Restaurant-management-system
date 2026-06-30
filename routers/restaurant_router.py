from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.restaurant_model import Restaurant
from schemas.restaurant_schema import RestaurantCreate,RestaurantUpdate
from utils.manager_admin import manager_or_admin


router = APIRouter(
    tags=["Restaurant Management"]
)


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# CREATE

@router.post("/create-restaurant")
def create_restaurant(
    data:RestaurantCreate,
    db:Session = Depends(get_db),
    user = Depends(manager_or_admin)
):

    check = db.query(Restaurant).filter(
        Restaurant.email == data.email
    ).first()

    if check:

        raise HTTPException(
            status_code=400,
            detail="Restaurant already exists"
        )

    restaurant = Restaurant(
        name=data.name,
        address=data.address,
        phone=data.phone,
        email=data.email
    )

    db.add(restaurant)
    db.commit()

    return {
        "message":"Restaurant Created"
    }


# GET ALL

@router.get("/get-restaurants")
def get_restaurants(
    db:Session = Depends(get_db)
):

    data = db.query(Restaurant).all()

    return data


# GET SINGLE

@router.get("/restaurant/{restaurant_id}")
def get_single_restaurant(
    restaurant_id:int,
    db:Session = Depends(get_db)
):

    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:

        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    return restaurant


# UPDATE

@router.put("/update-restaurant/{restaurant_id}")
def update_restaurant(
    restaurant_id:int,
    data:RestaurantUpdate,
    db:Session = Depends(get_db),
    user = Depends(manager_or_admin)
):

    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:

        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    restaurant.name = data.name
    restaurant.address = data.address
    restaurant.phone = data.phone
    restaurant.email = data.email

    db.commit()

    return {
        "message":"Restaurant Updated"
    }


# DELETE

@router.delete("/delete-restaurant/{restaurant_id}")
def delete_restaurant(
    restaurant_id:int,
    db:Session = Depends(get_db),
    user = Depends(manager_or_admin)
):

    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:

        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    db.delete(restaurant)
    db.commit()

    return {
        "message":"Restaurant Deleted"
    }