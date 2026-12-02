from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('home/', views.home, name='home'),
    path('add-to-cart/<int:item_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('bill/', views.bill, name='bill'),
    path('orders/', views.orders, name='orders'),
    path('foods/', views.food_list, name='food_list'),
    path('logout/', views.logout_view, name='logout'),
]
