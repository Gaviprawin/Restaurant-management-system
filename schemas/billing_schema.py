from pydantic import BaseModel


class BillingCreate(BaseModel):

    order_id:int


class TaxUpdate(BaseModel):

    tax:int


class DiscountUpdate(BaseModel):

    discount:int


class PaymentUpdate(BaseModel):

    payment_status:str