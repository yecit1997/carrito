from django.db import models
from apps.products.models import Product


class Cart:
    """
    Clase para manejar el carrito de compras usando sesiones de Django.
    No necesita ser un modelo de base de datos ya que se almacena en la sesión.
    """
    
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart
    
    def add(self, product, quantity=1):
        """
        Agregar un producto al carrito o incrementar su cantidad.
        """
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.price)
            }
        self.cart[product_id]['quantity'] += quantity
        self.save()
    
    def remove(self, product):
        """
        Remover un producto del carrito.
        """
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()
    
    def update_quantity(self, product, quantity):
        """
        Actualizar la cantidad de un producto en el carrito.
        """
        product_id = str(product.id)
        if product_id in self.cart:
            if quantity <= 0:
                self.remove(product)
            else:
                self.cart[product_id]['quantity'] = quantity
                self.save()
    
    def clear(self):
        """
        Limpiar todo el carrito.
        """
        self.cart = {}
        self.save()
    
    def save(self):
        """
        Guardar el carrito en la sesión.
        """
        self.session['cart'] = self.cart
        self.session.modified = True
    
    def __iter__(self):
        """
        Iterar sobre los productos en el carrito.
        """
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)  # pyright: ignore[reportAttributeAccessIssue]
        cart = self.cart.copy()
        
        for product in products:
            cart[str(product.id)]['product'] = product
        
        for item in cart.values():
            item['price'] = float(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item
    
    def __len__(self):
        """
        Contar el número de productos en el carrito.
        """
        return sum(item['quantity'] for item in self.cart.values())
    
    def get_total_price(self):
        """
        Calcular el precio total del carrito.
        """
        return sum(float(item['price']) * item['quantity'] for item in self.cart.values())
    
    def get_total_items(self):
        """
        Obtener el número total de items en el carrito.
        """
        return sum(item['quantity'] for item in self.cart.values())
