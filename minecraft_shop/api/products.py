from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from minecraft_shop.database.db import get_db
from minecraft_shop.database.models import Product
from minecraft_shop.database.schema import ProductCreateSchema, ProductOutSchema


product_router = APIRouter(prefix="/shop", tags=["Shop Items"])



@product_router.post("/", response_model=ProductOutSchema)
def create_product(
    item: ProductCreateSchema,
    db: Session = Depends(get_db)
):
    product = Product(**item.model_dump())

    db.add(product)
    db.commit()
    db.refresh(product)

    return product



@product_router.get("/", response_model=List[ProductOutSchema])
def get_products(db: Session = Depends(get_db)):

    return db.query(Product).all()



@product_router.get("/{product_id}", response_model=ProductOutSchema)
def get_product(product_id: int, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    return product



@product_router.put("/{product_id}", response_model=ProductOutSchema)
def update_product(
    product_id: int,
    item: ProductCreateSchema,
    db: Session = Depends(get_db)
):

    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    for key, value in item.model_dump().items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)

    return product



@product_router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    db.delete(product)
    db.commit()

    return {"message": "Item deleted"}