# appliances/views.py
from django.shortcuts import render
from django.http import HttpResponse

# Функция для главной страницы
def index_page(request):
    return render(request, 'index.html')

# Функция для страницы "О нас"
def about(request):
    return HttpResponse('Описание проекта: Магазин бытовой техники TechStore.')

# Функция для списка товаров
def catalog(request):
    return HttpResponse('Каталог товаров: холодильники, стиральные машины, микроволновки.')

# Функция для отображения конкретного товара по его ID
def product_detail(request, pk):
    return HttpResponse(f'Название товара {pk}')
