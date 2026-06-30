from pydantic import BaseModel


class MenuCreate(BaseModel):

    name:str
    price:int
    category_id:int
    image:str


class MenuUpdate(BaseModel):

    name:str
    price:int
    category_id:int
    image:str