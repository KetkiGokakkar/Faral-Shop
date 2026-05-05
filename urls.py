from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('order/', views.place_order, name='place_order'),
    path('order/<int:order_id>/', views.order_detail, name='order_detail')
]