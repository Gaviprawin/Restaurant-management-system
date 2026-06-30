from sqlalchemy import Column,Integer,String
from database import Base


class Restaurant(Base):

    __tablename__ = "restaurants"

    id = Column(Integer,primary_key=True,index=True)

    name = Column(String(100))
    address = Column(String(255))
    phone = Column(String(20))
    email = Column(String(100),unique=True)