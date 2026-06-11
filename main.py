from fastapi import FastAPI
import uvicorn

from minecraft_shop.admin.setup import setup_admin

from minecraft_shop.api import (
    users,
    auth,
    products,
    cart,
    favorite,
    review,
    orders,
    promocodes
)


app = FastAPI(
    title="Minecraft Shop API",
    version="1.0.0"
)


app.include_router(users.user_router)
app.include_router(auth.auth_router)
app.include_router(products.product_router)
app.include_router(cart.cart_router)
app.include_router(favorite.favorite_router)
app.include_router(review.review_router)
app.include_router(orders.order_router)
app.include_router(promocodes.promo_router)


setup_admin(app)



if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)