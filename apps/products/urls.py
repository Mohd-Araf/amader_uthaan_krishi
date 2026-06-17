from django.urls import path
from . import views

urlpatterns = [
    path('shop/', views.shop, name='shop'),
    path('cart/', views.cart, name='cart'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('confirm/', views.confirm_order, name='order_confirm'),
    path('accept/<int:item_id>/', views.supplier_accept, name='supplier_accept'),
    path('reject/<int:item_id>/', views.supplier_reject, name='supplier_reject'),
    path('confirm-page/', views.order_confirm, name='order_confirm_page'),

]