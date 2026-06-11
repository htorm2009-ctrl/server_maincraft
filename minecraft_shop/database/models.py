from .db import Base

from sqlalchemy import (
    Integer,
    String,
    Text,
    ForeignKey,
    Date,
    DateTime,
    Enum,
    Boolean
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from enum import Enum as PyEnum
from typing import Optional, List
from datetime import date, datetime


class ProductCategory(str, PyEnum):
    rank = "rank"          # привилегии
    case = "case"          # кейсы
    key = "key"            # ключи
    armor = "armor"        # наборы брони
    currency = "currency"  # валюта
    service = "service"    # разбан, смена ника и т.д.


class UserProfile(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))

    user_name: Mapped[str] = mapped_column(
        String,
        unique=True
    )

    email: Mapped[str] = mapped_column(
        String,
        unique=True
    )

    minecraft_nick: Mapped[str] = mapped_column(String)

    avatar: Mapped[Optional[str]] = mapped_column(
        String,
        nullable=True
    )

    password: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    balance: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    date_registered: Mapped[date] = mapped_column(
        Date,
        default=date.today
    )

    reviews: Mapped[List["ProductReview"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )

    favorites: Mapped[List["Favorite"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )

    tokens: Mapped[List["RefreshToken"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )


class RefreshToken(Base):
    __tablename__ = "refresh_token"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    token: Mapped[str] = mapped_column(String)

    created_date: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    user: Mapped["UserProfile"] = relationship(
        back_populates="tokens"
    )


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    title: Mapped[str] = mapped_column(String(100))

    image: Mapped[str] = mapped_column(String)

    description: Mapped[str] = mapped_column(Text)

    price: Mapped[int] = mapped_column(Integer)

    category: Mapped[ProductCategory] = mapped_column(
        Enum(ProductCategory)
    )

    stock: Mapped[int] = mapped_column(
        Integer,
        default=999
    )

    discount: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    reviews: Mapped[List["ProductReview"]] = relationship(
        back_populates="product",
        cascade="all, delete-orphan"
    )


class ProductReview(Base):
    __tablename__ = "product_reviews"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE")
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id", ondelete="CASCADE")
    )

    comment: Mapped[str] = mapped_column(Text)

    rating: Mapped[int] = mapped_column(Integer)

    user: Mapped["UserProfile"] = relationship(
        back_populates="reviews"
    )

    product: Mapped["Product"] = relationship(
        back_populates="reviews"
    )


class Favorite(Base):
    __tablename__ = "favorites"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id")
    )

    user: Mapped["UserProfile"] = relationship(
        back_populates="favorites"
    )


class Cart(Base):
    __tablename__ = "cart"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id")
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        default=1
    )


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    total_price: Mapped[int] = mapped_column(Integer)

    status: Mapped[str] = mapped_column(
        String(30),
        default="pending"
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )