from django.db import connection
from django.db.models import Sum, Avg, Count
from .models import Cuenta, Transaccion

def demonstracion_consultas():
    # 1. Uso de .raw()
    print("--- Consulta con .raw() ---")
    cuentas_ricas = Cuenta.objects.raw('SELECT * FROM gestion_cuenta WHERE saldo > 1000')
    for cuenta in cuentas_ricas:
        print(f"Cuenta: {cuenta.numero_cuenta}, Saldo: {cuenta.saldo}")

    # 2. Uso de connection.cursor()
    print("\n--- Consulta con Cursor (SQL puro) ---")
    with connection.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM gestion_cliente")
        row = cursor.fetchone()
        print(f"Total de clientes (vía cursor): {row[0]}")

    # 3. Consultas avanzadas con ORM (.filter, .exclude, .annotate)
    print("\n--- Consultas avanzadas ORM ---")
    
    # .filter() y .exclude()
    cuentas_clp = Cuenta.objects.filter(moneda='CLP').exclude(saldo=0)
    print(f"Cuentas en CLP con saldo positivo: {cuentas_clp.count()}")

    # .annotate() - Sumar el total de transacciones por cuenta
    resumen_cuentas = Cuenta.objects.annotate(
        total_gastado=Sum('transacciones__monto'),
        num_transacciones=Count('transacciones')
    )
    
    for c in resumen_cuentas:
        print(f"Cuenta {c.numero_cuenta}: {c.num_transacciones} transacciones, Total: {c.total_gastado or 0}")

if __name__ == "__main__":
    # Esto es solo para referencia de cómo se llamarían
    pass
