from fastapi import APIRouter, Depends
from app.database import Session
from app.models import Product

products_router = APIRouter()

@products_router.get("/api/products")
def get_products():
    products = Session.query(Product).all()
    return {"products": products}

@products_router.get("/api/products/{product_id}")
def get_product(product_id: int):
    product = Session.query(Product).get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product