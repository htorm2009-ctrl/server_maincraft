from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from minecraft_shop.database.db import get_db
from minecraft_shop.database.models import Favorite, Product, UserProfile
from minecraft_shop.database.schema import FavoriteInputSchema, FavoriteOutSchema


favorite_router = APIRouter(prefix="/favorites", tags=["Favorites"])



@favorite_router.post("/", response_model=FavoriteOutSchema)
def add_favorite(
    item: FavoriteInputSchema,
    db: Session = Depends(get_db)
):
    user = db.query(UserProfile).filter(UserProfile.id == item.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Player not found")

    product = db.query(Product).filter(Product.id == item.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Item not found")

    existing = db.query(Favorite).filter(
        Favorite.user_id == item.user_id,
        Favorite.product_id == item.product_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Already in favorites"
        )

    fav = Favorite(**item.model_dump())
    db.add(fav)
    db.commit()
    db.refresh(fav)

    return fav



@favorite_router.get("/user/{user_id}", response_model=List[FavoriteOutSchema])
def get_user_favorites(user_id: int, db: Session = Depends(get_db)):

    return db.query(Favorite).filter(
        Favorite.user_id == user_id
    ).all()



@favorite_router.delete("/{favorite_id}")
def remove_favorite(favorite_id: int, db: Session = Depends(get_db)):

    fav = db.query(Favorite).filter(
        Favorite.id == favorite_id
    ).first()

    if not fav:
        raise HTTPException(status_code=404, detail="Favorite not found")

    db.delete(fav)
    db.commit()

    return {"message": "Removed from favorites"}