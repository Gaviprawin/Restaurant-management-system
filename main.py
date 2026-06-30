from fastapi import FastAPI
from database import Base,engine


from models import user_model
from models import role_model
from models import restaurant_model
from models import table_model
from models import category_model
from models import menu_model
from models import order_model
from models import billing_model
from models import inventory_model
from models import report_model
from models import notification_model
from models import audit_log_model

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Restaurant Management System"
)


from routers import auth_router
from routers import role_router
from routers import restaurant_router
from routers import table_router
from routers import category_router
from routers import menu_router
from routers import order_router
from routers import kitchen_router
from routers import billing_router
from routers import inventory_router
from routers import report_router
from routers import notification_router
from routers import audit_log_router

app.include_router(auth_router.router)
app.include_router(role_router.router)
app.include_router(restaurant_router.router)
app.include_router(table_router.router)
app.include_router(category_router.router)
app.include_router(menu_router.router)
app.include_router(order_router.router)
app.include_router(kitchen_router.router)
app.include_router(billing_router.router)
app.include_router(inventory_router.router)
app.include_router(report_router.router)
app.include_router(notification_router.router)
app.include_router(audit_log_router.router)

@app.get("/")
def home():

    return {
        "message":"Restaurant API Running"
    }