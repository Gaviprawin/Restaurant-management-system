from sqlalchemy import Column,Integer,String,ForeignKey
from database import Base


class Billing(Base):

    __tablename__ = "billing"

    id = Column(Integer,primary_key=True,index=True)

    order_id = Column(
        Integer,
        ForeignKey("orders.id")
    )

    subtotal = Column(Integer)

    tax = Column(Integer,default=0)

    discount = Column(Integer,default=0)

    final_amount = Column(Integer)

    payment_status = Column(
        String(50),
        default="Pending"
    )