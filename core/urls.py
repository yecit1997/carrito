from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', include('apps.products.urls')),
    path('cart/', include('apps.cart.urls')),
    path('', include('apps.products.urls')),  # Página principal muestra productos
]
