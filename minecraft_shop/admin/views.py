from sqladmin import ModelView

from minecraft_shop.database.models import (
    UserProfile,
    Product,
    ProductReview,
    Favorite,
    Cart,
    Order
)



class PlayerAdmin(ModelView, model=UserProfile):
    column_list = [
        UserProfile.id,
        UserProfile.first_name,
        UserProfile.last_name,
        UserProfile.user_name,
        UserProfile.email,
        UserProfile.minecraft_nick,
        UserProfile.balance,
        UserProfile.date_registered,
    ]

    column_searchable_list = [
        UserProfile.user_name,
        UserProfile.email,
        UserProfile.minecraft_nick,
    ]



class ShopItemAdmin(ModelView, model=Product):
    column_list = [
        Product.id,
        Product.title,
        Product.price,
        Product.category,
        Product.stock,
        Product.discount,
        Product.is_active,
    ]

    column_searchable_list = [
        Product.title,
    ]

    column_filters = [
        Product.category,
        Product.is_active,
    ]



class ReviewAdmin(ModelView, model=ProductReview):
    column_list = [
        ProductReview.id,
        ProductReview.user_id,
        ProductReview.product_id,
        ProductReview.rating,
        ProductReview.comment,
    ]

    column_filters = [
        ProductReview.rating,
    ]



class WishlistAdmin(ModelView, model=Favorite):
    column_list = [
        Favorite.id,
        Favorite.user_id,
        Favorite.product_id,
    ]



class CartAdmin(ModelView, model=Cart):
    column_list = [
        Cart.id,
        Cart.user_id,
        Cart.product_id,
        Cart.quantity,
    ]



class OrderAdmin(ModelView, model=Order):
    column_list = [
        Order.id,
        Order.user_id,
        Order.total_price,
        Order.status,
        Order.created_at,
    ]

    column_filters = [
        Order.status,
    ]