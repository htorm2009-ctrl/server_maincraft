from fastapi import FastAPI
from sqladmin import Admin

from minecraft_shop.database.db import engine

from .views import (
    PlayerAdmin,
    ShopItemAdmin,
    ReviewAdmin,
    WishlistAdmin,
    CartAdmin,
    OrderAdmin
)


def setup_admin(app: FastAPI):
    admin = Admin(app, engine)

    admin.add_view(PlayerAdmin)
    admin.add_view(ShopItemAdmin)
    admin.add_view(ReviewAdmin)
    admin.add_view(WishlistAdmin)
    admin.add_view(CartAdmin)
    admin.add_view(OrderAdmin)