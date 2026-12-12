from django.urls import path
from .import views

urlpatterns = [
    path('',views.home, name='home'),
    path('signup/',views.signup, name='signup'),
    path('login/',views.user_login, name='login'),
    path('logout/',views.user_logout, name='logout'),
    path('manage-products/',views.manage_products,name='manage_products'),
    path('add-to-cart/<int:product_id>/',views.add_to_cart,name='add_to_cart'),
    path('cart/',views.view_cart,name='view_cart'),
    path('update-cart/<int:product_id>/',views.update_cart,name='update_cart'),
    path('remove-from-cart/<int:product_id>/',views.remove_from_cart,name='remove_from_cart'),
    path('manage-products/', views.manage_products, name='manage_products'),
    path('products/<int:product_id>/edit/', views.update_product, name='update_product'),
    path('products/<int:product_id>/delete/', views.delete_product, name='delete_product'),
    path('update-cart/<int:product_id>/', views.update_cart, name='update_cart'),
    path('remove-from-cart/<int:product_id>/', views.remove_from_cart, name='remove_from_cart')
]