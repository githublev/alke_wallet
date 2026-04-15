import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'alke_wallet.settings')
django.setup()

from django.contrib.auth.models import User
from gestion.models import Cliente, Cuenta, Categoria

def seed():
    # 1. Crear Superusuario
    if not User.objects.filter(username='admin').exists():
        admin = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print("Superusuario creado: admin / admin123")
    else:
        admin = User.objects.get(username='admin')

    # 2. Crear Cliente
    if not Cliente.objects.filter(user=admin).exists():
        cliente = Cliente.objects.create(user=admin, rut='12.345.678-9', telefono='+56912345678')
        print("Perfil de Cliente creado para admin")
    else:
        cliente = Cliente.objects.get(user=admin)

    # 3. Crear Categorías
    cats = ['Salud', 'Alimentación', 'Tecnología', 'Transporte']
    for cat_name in cats:
        Categoria.objects.get_or_create(nombre=cat_name)
    print("Categorías creadas")

    # 4. Crear Cuenta inicial
    Cuenta.objects.get_or_create(
        cliente=cliente, 
        numero_cuenta='777-888-999',
        defaults={'saldo': 50000.00, 'moneda': 'CLP'}
    )
    print("Cuenta demo creada")

if __name__ == '__main__':
    seed()
