from pydantic import BaseModel,EmailStr


class RestaurantCreate(BaseModel):

    name:str
    address:str
    phone:str
    email:EmailStr


class RestaurantUpdate(BaseModel):

    name:str
    address:str
    phone:str
    email:EmailStr