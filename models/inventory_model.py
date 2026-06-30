from sqlalchemy import Column,Integer,String
from database import Base


class Inventory(Base):

    __tablename__ = "inventory"

    id = Column(Integer,primary_key=True,index=True)

    ingredient_name = Column(String(100),unique=True)

    quantity = Column(Integer)

    unit = Column(String(50))