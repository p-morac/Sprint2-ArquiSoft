import os
import django
import uuid
import random
from django.utils import timezone

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "provesiwms.settings")
django.setup()

from devoluciones.models import Pedido, Devolucion, Inventario

def run():
    print("📦 Poblando base de datos con datos de prueba...")

    skus = ["SKU-123", "SKU-456", "SKU-789", "SKU-ABC", "SKU-XYZ"]
    for sku in skus:
        inv, created = Inventario.objects.get_or_create(sku=sku)
        if created:
            inv.stock = random.randint(10, 50)
            inv.save()
            print(f"✔ Inventario creado: {sku} con stock {inv.stock}")
        else:
            print(f"✔ Inventario existente: {sku} con stock {inv.stock}")

    for i in range(10):
        sku = random.choice(skus)
        cantidad = random.randint(1, 5)
        pedido = Pedido.objects.create(
            id_pedido=uuid.uuid4(),
            sku=sku,
            cantidad=cantidad,
            estado="Por verificar"
        )
        print(f"📝 Pedido creado: {pedido.id_pedido} ({pedido.sku}, {pedido.cantidad})")

        if random.choice([True, False]):
            devolucion = Devolucion.objects.create(
                pedido=pedido,
                motivo=random.choice(["Defectuoso", "No era lo esperado", "Error en envío"]),
                fecha=timezone.now()
            )
            print(f"🔄 Devolución creada: {devolucion.id_devolucion} para pedido {pedido.id_pedido}")

            inv = Inventario.objects.get(sku=pedido.sku)
            print(f"📊 Stock actualizado para {pedido.sku}: {inv.stock}")

    print("✅ Población completada.")

if __name__ == "__main__":
    run()
