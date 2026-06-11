from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from minecraft_shop.database.db import get_db
from minecraft_shop.database.models import Order, Cart, UserProfile, Product
from minecraft_shop.database.schema import OrderOutSchema


order_router = APIRouter(prefix="/orders", tags=["Orders"])



@order_router.post("/{user_id}", response_model=dict)
def create_order(user_id: int, db: Session = Depends(get_db)):

    user = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Player not found")

    cart_items = db.query(Cart).filter(Cart.user_id == user_id).all()

    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    total_price = 0

    for item in cart_items:
        product = db.query(Product).filter(Product.id == item.product_id).first()

        if not product:
            continue

        total_price += product.price * item.quantity

    if user.balance < total_price:
        raise HTTPException(status_code=400, detail="Not enough coins")

    user.balance -= total_price

    order = Order(
        user_id=user_id,
        total_price=total_price,
        status="paid",
        created_at=datetime.utcnow()
    )

    db.add(order)

    for item in cart_items:
        db.delete(item)

    db.commit()
    db.refresh(order)

    return {
        "message": "Purchase successful",
        "total_price": total_price,
        "order_id": order.id
    }



@order_router.get("/user/{user_id}", response_model=List[OrderOutSchema])
def get_user_orders(user_id: int, db: Session = Depends(get_db)):

    orders = db.query(Order).filter(Order.user_id == user_id).all()

    return orders



@order_router.get("/{order_id}", response_model=OrderOutSchema)
def get_order(order_id: int, db: Session = Depends(get_db)):

    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order