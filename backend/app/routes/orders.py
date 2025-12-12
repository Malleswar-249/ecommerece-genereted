from fastapi import APIRouter, Depends
from app.database import Session
from app.models import Order

orders_router = APIRouter()

@orders_router.get("/api/orders")
def get_orders():
    orders = Session.query(Order).all()
    return {"orders": orders}

@orders_router.get("/api/orders/{order_id}")
def get_order(order_id: int):
    order = Session.query(Order).get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")