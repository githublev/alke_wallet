from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

# Modelo N:N - Categorías para las transacciones
class Categoria(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"

# Modelo 1:1 - Relación con el Usuario de Django
class Cliente(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    rut = models.CharField(max_length=12, unique=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} ({self.rut})"

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

# Modelo N:1 - Cuentas vinculadas a un Cliente
class Cuenta(models.Model):
    TIPOS_MONEDA = [
        ('CLP', 'Peso Chileno'),
        ('USD', 'Dólar Estadounidense'),
    ]
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='cuentas')
    numero_cuenta = models.CharField(max_length=20, unique=True)
    saldo = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        default=0.00,
        validators=[MinValueValidator(0)]
    )
    moneda = models.CharField(max_length=3, choices=TIPOS_MONEDA, default='CLP')

    def __str__(self):
        return f"{self.numero_cuenta} - {self.cliente.user.last_name}"

    class Meta:
        verbose_name = "Cuenta"
        verbose_name_plural = "Cuentas"

# Modelo con relaciones Many-to-One y Many-to-Many
class Transaccion(models.Model):
    TIPOS_TRANSACCION = [
        ('D', 'Depósito'),
        ('R', 'Retiro'),
        ('T', 'Transferencia'),
    ]
    cuenta = models.ForeignKey(Cuenta, on_delete=models.CASCADE, related_name='transacciones')
    monto = models.DecimalField(
        max_digits=12, 
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    tipo = models.CharField(max_length=1, choices=TIPOS_TRANSACCION)
    descripcion = models.CharField(max_length=200, blank=True)
    fecha = models.DateTimeField(auto_now_add=True)
    
    # Relación Muchos a Muchos (N:N)
    categorias = models.ManyToManyField(Categoria, related_name='transacciones', blank=True)

    def __str__(self):
        return f"TX {self.id}: {self.monto} ({self.get_tipo_display()})"

    class Meta:
        verbose_name = "Transacción"
        verbose_name_plural = "Transacciones"


