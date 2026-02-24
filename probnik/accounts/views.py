from django.shortcuts import render
from .models import *
from django.contrib.auth.decorators import login_required


def product_list(request):
    products = Product.objects.all()

    category = request.GET.get('category')
    if category:
        products = products.filter(category__id=category)

    categories = Category.objects.all()

    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': categories
    })


@login_required
def order_list(request):
    orders = Order.objects.all()
    return render(request, 'products/order_list.html', {
        'orders': orders
    })