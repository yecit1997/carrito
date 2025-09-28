from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
# from .forms import ProductForm

def product_list(request):
    products = Product.objects.all().order_by('id')  # pyright: ignore[reportAttributeAccessIssue]
    context = {
        'products': products
    }
    return render(request, 'products/product_list.html', context)


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    context = {
        'product': product
    }
    return render(request, 'products/product_detail.html', context)
