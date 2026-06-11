from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from minecraft_shop.database.models import ProductReview
from minecraft_shop.database.schema import (
    ProductReviewInputSchema,
    ProductReviewOutSchema
)
from minecraft_shop.database.db import get_db


review_router = APIRouter(prefix="/reviews", tags=["Reviews"])



@review_router.post("/", response_model=ProductReviewOutSchema)
def create_review(
    review: ProductReviewInputSchema,
    db: Session = Depends(get_db)
):
    review_db = ProductReview(**review.model_dump())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db



@review_router.get("/", response_model=List[ProductReviewOutSchema])
def list_reviews(db: Session = Depends(get_db)):
    return db.query(ProductReview).all()



@review_router.get("/{review_id}", response_model=ProductReviewOutSchema)
def detail_review(review_id: int, db: Session = Depends(get_db)):

    review_db = db.query(ProductReview).filter(
        ProductReview.id == review_id
    ).first()

    if not review_db:
        raise HTTPException(
            status_code=404,
            detail="Review not found"
        )

    return review_db



@review_router.put("/{review_id}", response_model=ProductReviewOutSchema)
def update_review(
    review_id: int,
    review: ProductReviewInputSchema,
    db: Session = Depends(get_db)
):

    review_db = db.query(ProductReview).filter(
        ProductReview.id == review_id
    ).first()

    if not review_db:
        raise HTTPException(
            status_code=404,
            detail="Review not found"
        )

    for key, value in review.model_dump().items():
        setattr(review_db, key, value)

    db.commit()
    db.refresh(review_db)

    return review_db



@review_router.delete("/{review_id}")
def delete_review(review_id: int, db: Session = Depends(get_db)):

    review_db = db.query(ProductReview).filter(
        ProductReview.id == review_id
    ).first()

    if not review_db:
        raise HTTPException(
            status_code=404,
            detail="Review not found"
        )

    db.delete(review_db)
    db.commit()

    return {"message": "Review deleted"}