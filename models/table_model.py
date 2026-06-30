from sqlalchemy import Column,Integer,String,ForeignKey
from database import Base


class Table(Base):

    __tablename__ = "tables"

    id = Column(Integer,primary_key=True,index=True)

    table_number = Column(Integer,unique=True)

    capacity = Column(Integer)

    status = Column(String(50),default="Available")

    restaurant_id = Column(
        Integer,
        ForeignKey("restaurants.id")
    )