from django.contrib import admin
from .models import Cliente, Cuenta, Transaccion, Categoria

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('user', 'rut', 'telefono', 'fecha_registro')
    search_fields = ('user__username', 'rut', 'user__email')

@admin.register(Cuenta)
class CuentaAdmin(admin.ModelAdmin):
    list_display = ('numero_cuenta', 'cliente', 'saldo', 'moneda')
    list_filter = ('moneda',)
    search_fields = ('numero_cuenta', 'cliente__user__username')

@admin.register(Transaccion)
class TransaccionAdmin(admin.ModelAdmin):
    list_display = ('id', 'cuenta', 'monto', 'tipo', 'fecha')
    list_filter = ('tipo', 'fecha')
    search_fields = ('descripcion', 'cuenta__numero_cuenta')
    filter_horizontal = ('categorias',)

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
    search_fields = ('nombre',)

