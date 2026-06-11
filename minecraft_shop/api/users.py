from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from minecraft_shop.database.db import get_db
from minecraft_shop.database.models import UserProfile
from minecraft_shop.database.schema import UserProfileOutSchema, UserProfileInputSchema


user_router = APIRouter(prefix="/players", tags=["Players"])



@user_router.post("/", response_model=UserProfileOutSchema)
def create_player(
    user: UserProfileInputSchema,
    db: Session = Depends(get_db)
):

    exists = db.query(UserProfile).filter(
        (UserProfile.user_name == user.user_name) |
        (UserProfile.email == user.email)
    ).first()

    if exists:
        raise HTTPException(status_code=400, detail="Player already exists")

    player = UserProfile(
        first_name=user.first_name,
        last_name=user.last_name,
        user_name=user.user_name,
        email=user.email,
        minecraft_nick=user.user_name,
        age=user.age,
        phone_number=user.phone_number,
        password=user.password
    )

    db.add(player)
    db.commit()
    db.refresh(player)

    return player



@user_router.get("/", response_model=List[UserProfileOutSchema])
def get_players(db: Session = Depends(get_db)):

    return db.query(UserProfile).all()



@user_router.get("/{player_id}", response_model=UserProfileOutSchema)
def get_player(player_id: int, db: Session = Depends(get_db)):

    player = db.query(UserProfile).filter(UserProfile.id == player_id).first()

    if not player:
        raise HTTPException(status_code=404, detail="Player not found")

    return player



@user_router.put("/{player_id}", response_model=UserProfileOutSchema)
def update_player(
    player_id: int,
    data: UserProfileInputSchema,
    db: Session = Depends(get_db)
):

    player = db.query(UserProfile).filter(UserProfile.id == player_id).first()

    if not player:
        raise HTTPException(status_code=404, detail="Player not found")

    for key, value in data.model_dump().items():
        setattr(player, key, value)

    db.commit()
    db.refresh(player)

    return player



@user_router.delete("/{player_id}")
def delete_player(player_id: int, db: Session = Depends(get_db)):

    player = db.query(UserProfile).filter(UserProfile.id == player_id).first()

    if not player:
        raise HTTPException(status_code=404, detail="Player not found")

    db.delete(player)
    db.commit()

    return {"message": "Player deleted"}