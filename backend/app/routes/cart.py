from fastapi import APIRouter, Depends
from app.database import Session
from app.models import Cart

from app.utils import get_user

cart_router = APIRouter()

@cart_router.post("/api/cart")
def add_to_cart(product_id: int, quantity: int):
    user = get_user()
    cart = Cart(product_id=product_id, quantity=quantity)
    Session.add(cart)
    Session.commit()
    return {"cart": cart}

@cart_router.get("/api/cart")
def get_cart():
    user = get_user()
    cart = Session.query(Cart).filter(Cart.user_id == user.id).all()
    return {"cart": cart}