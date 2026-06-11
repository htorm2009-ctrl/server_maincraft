from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from datetime import datetime

from minecraft_shop.database.db import get_db
from minecraft_shop.database.models import PromoCode, UserProfile


promo_router = APIRouter(prefix="/promo", tags=["PromoCodes"])



@promo_router.post("/")
def create_promo(
    code: str,
    discount: int,
    max_uses: int,
    db: Session = Depends(get_db)
):

    existing = db.query(PromoCode).filter(PromoCode.code == code).first()
    if existing:
        raise HTTPException(status_code=400, detail="Code already exists")

    promo = PromoCode(
        code=code,
        discount=discount,
        max_uses=max_uses,
        used_count=0,
        is_active=True,
        created_at=datetime.utcnow()
    )

    db.add(promo)
    db.commit()
    db.refresh(promo)

    return promo



@promo_router.post("/apply")
def apply_promo(
    user_id: int,
    code: str,
    db: Session = Depends(get_db)
):

    user = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Player not found")

    promo = db.query(PromoCode).filter(PromoCode.code == code).first()

    if not promo:
        raise HTTPException(status_code=404, detail="Invalid promo code")

    if not promo.is_active:
        raise HTTPException(status_code=400, detail="Promo inactive")

    if promo.used_count >= promo.max_uses:
        raise HTTPException(status_code=400, detail="Promo limit reached")

    bonus = int(user.balance * promo.discount / 100)
    user.balance += bonus

    promo.used_count += 1

    db.commit()

    return {
        "message": "Promo applied",
        "bonus_added": bonus,
        "new_balance": user.balance
    }



@promo_router.get("/")
def get_promos(db: Session = Depends(get_db)):
    return db.query(PromoCode).all()



@promo_router.delete("/{promo_id}")
def delete_promo(promo_id: int, db: Session = Depends(get_db)):

    promo = db.query(PromoCode).filter(PromoCode.id == promo_id).first()

    if not promo:
        raise HTTPException(status_code=404, detail="Promo not found")

    db.delete(promo)
    db.commit()

    return {"message": "Promo deleted"}