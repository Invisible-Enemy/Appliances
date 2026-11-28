# appliances/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_page),                                # Для ''
    path('about/', views.about),                               # Для 'about/'
    path('catalog/', views.catalog),                           # Для 'каталог товаров/'
    path('product/<int:pk>/', views.product_detail),           # Для 'товар/1/', 'товар/2/' и т.д.
]
