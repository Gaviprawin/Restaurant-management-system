from pydantic import BaseModel


class TableCreate(BaseModel):

    table_number:int
    capacity:int
    restaurant_id:int


class TableUpdate(BaseModel):

    capacity:int
    status:str


class ReserveTable(BaseModel):

    status:str