from .models import Cart


def cart(request):
    """
    Context processor para incluir información del carrito en todas las plantillas.
    """
    return {
        'cart': Cart(request),
        'cart_total_items': Cart(request).get_total_items(),
        'cart_total_price': Cart(request).get_total_price(),
    }
