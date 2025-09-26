from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Devolucion, Inventario

@receiver(post_save, sender=Devolucion)
def actualizar_stock_post_devolucion(sender, instance, created, **kwargs):
    if created:  # Solo cuando se crea una devolución nueva
        pedido = instance.pedido
        sku = pedido.sku
        cantidad = pedido.cantidad

        inventario, _ = Inventario.objects.get_or_create(sku=sku)
        inventario.actualizar_stock(cantidad)
