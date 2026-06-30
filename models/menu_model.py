from sqlalchemy import Column,Integer,String,ForeignKey
from database import Base


class MenuItem(Base):

    __tablename__ = "menu_items"

    id = Column(Integer,primary_key=True,index=True)

    name = Column(String(100))

    price = Column(Integer)

    image = Column(String(255),nullable=True)

    category_id = Column(
        Integer,
        ForeignKey("categories.id")
    )