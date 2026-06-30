from pydantic import BaseModel


class ReportCreate(BaseModel):
    report_type: str
    total_orders: int
    revenue: float
    top_item: str