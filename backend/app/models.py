from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from app.database import Base

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    password = Column(String)
    phone = Column(String)

    def __repr__(self):
        return f"User(id={self.id}, email='{self.email}', phone='{self.phone}')"

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Float)
    stock = Column(Integer)
    rating = Column(Float)

    def __repr__(self):
        return f"Product(id={self.id}, name='{self.name}', price={self.price}, stock={self.stock}, rating={self.rating})"

class Cart(Base):
    __tablename__ = 'cart'
    id = Column(Integer, primary_key=True)
    product_id = Column(Integer)
    quantity = Column(Integer)

    def __repr__(self):
        return f"Cart(id={self.id}, product_id={self.product_id}, quantity={self.quantity})"

class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    status = Column(String)
    total = Column(Float)

    def __repr__(self):
        return f"Order(id={self.id}, status='{self.status}', total={self.total})"