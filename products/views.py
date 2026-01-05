from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Product, Category

class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'  # برای دسترسی در قالب

class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/product_detail.html'
