from fastapi import FastAPI
from dotenv import load_dotenv
from app.settings import Settings
from app.database import engine
from app.routes import auth_router, products_router, cart_router, checkout_router, orders_router, admin_router

load_dotenv()
settings = Settings()

app = FastAPI()

app.include_router(auth_router)
app.include_router(products_router)
app.include_router(cart_router)
app.include_router(checkout_router)
app.include_router(orders_router)
app.include_router(admin_router)