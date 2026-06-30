from pydantic import BaseModel


class NotificationCreate(BaseModel):

    customer_name:str
    message:str
    status:str