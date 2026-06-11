from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from minecraft_shop.database.models import Cart, Product, UserProfile
from minecraft_shop.database.db import get_db
from minecraft_shop.database.schema import CartInputSchema, CartOutSchema


cart_router = APIRouter(prefix="/cart", tags=["Cart"])



@cart_router.post("/", response_model=CartOutSchema)
def add_to_cart(
    item: CartInputSchema,
    db: Session = Depends(get_db)
):
    user = db.query(UserProfile).filter(UserProfile.id == item.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Player not found")

    product = db.query(Product).filter(Product.id == item.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Item not found")

    existing = db.query(Cart).filter(
        Cart.user_id == item.user_id,
        Cart.product_id == item.product_id
    ).first()

    if existing:
        existing.quantity += item.quantity
        db.commit()
        db.refresh(existing)
        return existing

    cart_item = Cart(**item.model_dump())
    db.add(cart_item)
    db.commit()
    db.refresh(cart_item)

    return cart_item



@cart_router.get("/user/{user_id}", response_model=List[CartOutSchema])
def get_user_cart(user_id: int, db: Session = Depends(get_db)):

    return db.query(Cart).filter(Cart.user_id == user_id).all()



@cart_router.put("/{cart_id}", response_model=CartOutSchema)
def update_cart(
    cart_id: int,
    quantity: int,
    db: Session = Depends(get_db)
):

    cart_item = db.query(Cart).filter(Cart.id == cart_id).first()

    if not cart_item:
        raise HTTPException(status_code=404, detail="Cart item not found")

    cart_item.quantity = quantity

    db.commit()
    db.refresh(cart_item)

    return cart_item



@cart_router.delete("/{cart_id}")
def delete_cart_item(cart_id: int, db: Session = Depends(get_db)):

    cart_item = db.query(Cart).filter(Cart.id == cart_id).first()

    if not cart_item:
        raise HTTPException(status_code=404, detail="Cart item not found")

    db.delete(cart_item)
    db.commit()

    return {"message": "Item removed from cart"}