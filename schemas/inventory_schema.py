from pydantic import BaseModel


class InventoryCreate(BaseModel):

    ingredient_name:str
    quantity:int
    unit:str


class StockIn(BaseModel):

    quantity:int


class StockOut(BaseModel):

    quantity:int