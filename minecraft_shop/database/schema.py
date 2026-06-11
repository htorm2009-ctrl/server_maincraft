from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, datetime
from enum import Enum

from .models import ProductCategory



class UserLoginSchema(BaseModel):
    user_name: str
    password: str


class UserOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    user_name: str
    email: EmailStr
    minecraft_nick: str
    avatar: Optional[str] = None
    balance: int
    date_registered: date

    class Config:
        from_attributes = True


class UserCreateSchema(BaseModel):
    first_name: str
    last_name: str
    user_name: str
    email: EmailStr
    minecraft_nick: str
    password: str
    avatar: Optional[str] = None



class ProductOutSchema(BaseModel):
    id: int
    title: str
    image: str
    description: str
    price: int
    category: ProductCategory
    stock: int
    discount: int
    is_active: bool

    class Config:
        from_attributes = True


class ProductCreateSchema(BaseModel):
    title: str
    image: str
    description: str
    price: int
    category: ProductCategory
    stock: Optional[int] = 999
    discount: Optional[int] = 0
    is_active: Optional[bool] = True



class ProductReviewOutSchema(BaseModel):
    id: int
    user_id: int
    product_id: int
    comment: str
    rating: int

    class Config:
        from_attributes = True


class ProductReviewCreateSchema(BaseModel):
    user_id: int
    product_id: int
    comment: str
    rating: int



class FavoriteOutSchema(BaseModel):
    id: int
    user_id: int
    product_id: int

    class Config:
        from_attributes = True


class FavoriteCreateSchema(BaseModel):
    user_id: int
    product_id: int



class CartOutSchema(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int

    class Config:
        from_attributes = True


class CartCreateSchema(BaseModel):
    user_id: int
    product_id: int
    quantity: Optional[int] = 1



class OrderOutSchema(BaseModel):
    id: int
    user_id: int
    total_price: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class OrderCreateSchema(BaseModel):
    user_id: int
    total_price: int
    status: Optional[str] = "pending"