from pydantic import BaseModel


class AuditLogCreate(BaseModel):

    action:str
    performed_by:str
    details:str