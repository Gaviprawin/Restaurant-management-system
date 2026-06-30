from sqlalchemy import Column,Integer,String
from database import Base


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(Integer,primary_key=True,index=True)

    action = Column(String(100))

    performed_by = Column(String(100))

    details = Column(String(300))