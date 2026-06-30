from sqlalchemy import Column, Integer, String, Float
from database import Base


class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    report_type = Column(String(100))
    total_orders = Column(Integer)
    revenue = Column(Float)
    top_item = Column(String(100))