from fastapi import APIRouter, Depends
from app.database import Session
from app.models import Order

checkout_router = APIRouter()

@checkout_router.post("/api/checkout")
def checkout(payment_method: str, address: str):
    order = Order(status="pending", total=0.0)
    Session.add(order)
    Session.commit()
    return {"order_id": order.id}