from sqlalchemy import Column,Integer,String,ForeignKey
from database import Base


class Order(Base):

    __tablename__ = "orders"

    id = Column(Integer,primary_key=True,index=True)

    customer_name = Column(String(100))

    menu_id = Column(
        Integer,
        ForeignKey("menu_items.id")
    )

    quantity = Column(Integer)

    total_price = Column(Integer)

    status = Column(
        String(50),
        default="Pending"
    )

    table_id = Column(
        Integer,
        ForeignKey("tables.id")
    )