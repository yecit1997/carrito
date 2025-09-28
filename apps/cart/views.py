from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from apps.products.models import Product
from .models import Cart


def cart_detail(request):
    """
    Vista para mostrar el detalle del carrito.
    """
    cart = Cart(request)
    context = {
        'cart': cart,
        'total_price': cart.get_total_price(),
        'total_items': cart.get_total_items()
    }
    return render(request, 'cart/cart_detail.html', context)


def cart_add(request, product_id):
    """
    Vista para agregar un producto al carrito.
    """
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    
    # Obtener cantidad del formulario o usar 1 por defecto
    quantity = int(request.POST.get('quantity', 1))
    
    cart.add(product, quantity)
    messages.success(request, f'{product.name} agregado al carrito')
    
    # Redirigir a la página anterior o al detalle del producto
    return redirect(request.META.get('HTTP_REFERER', 'products:product_list'))


def cart_remove(request, product_id):
    """
    Vista para remover un producto del carrito.
    """
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    cart.remove(product)
    messages.success(request, f'{product.name} removido del carrito')
    return redirect('cart:cart_detail')


def cart_update_quantity(request, product_id):
    """
    Vista para actualizar la cantidad de un producto en el carrito.
    """
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    
    quantity = int(request.POST.get('quantity', 1))
    cart.update_quantity(product, quantity)
    
    if quantity > 0:
        messages.success(request, f'Cantidad de {product.name} actualizada')
    else:
        messages.success(request, f'{product.name} removido del carrito')
    
    return redirect('cart:cart_detail')


def cart_clear(request):
    """
    Vista para limpiar todo el carrito.
    """
    cart = Cart(request)
    cart.clear()
    messages.success(request, 'Carrito limpiado')
    return redirect('cart:cart_detail')
