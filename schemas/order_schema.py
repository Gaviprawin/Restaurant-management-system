from pydantic import BaseModel


class OrderCreate(BaseModel):

    customer_name:str
    menu_id:int
    quantity:int
    table_id:int


class OrderUpdate(BaseModel):

    quantity:int


class OrderStatus(BaseModel):

    status:str