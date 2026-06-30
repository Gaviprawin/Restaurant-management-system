from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from models.report_model import Report
from schemas.report_schema import ReportCreate

router = APIRouter(tags=["Reports"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Generate Report
@router.post("/generate-report")
def generate_report(
    data: ReportCreate,
    db: Session = Depends(get_db)
):

    report = Report(
        report_type=data.report_type,
        total_orders=data.total_orders,
        revenue=data.revenue,
        top_item=data.top_item
    )

    db.add(report)
    db.commit()

    return {
        "message": "Report Generated"
    }


# Daily Sales
@router.get("/daily-sales")
def daily_sales(
    db: Session = Depends(get_db)
):

    data = db.query(Report).filter(
        Report.report_type == "Daily Sales"
    ).all()

    return data


# Revenue Report
@router.get("/revenue-report")
def revenue_report(
    db: Session = Depends(get_db)
):

    data = db.query(Report).all()

    total_revenue = sum(
        report.revenue for report in data
    )

    return {
        "Total Revenue": total_revenue
    }


# Order Statistics
@router.get("/order-statistics")
def order_statistics(
    db: Session = Depends(get_db)
):

    data = db.query(Report).all()

    total_orders = sum(
        report.total_orders for report in data
    )

    return {
        "Total Orders": total_orders
    }


# Top Selling Items
@router.get("/top-selling-items")
def top_selling_items(
    db: Session = Depends(get_db)
):

    data = db.query(Report).all()

    items = [report.top_item for report in data]

    return {
        "Top Items": items
    }