from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('orders/', views.order_list, name='order_list'),
]