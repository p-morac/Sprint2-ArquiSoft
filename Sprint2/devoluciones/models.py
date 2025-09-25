from django.db import models
from django.utils import timezone
import uuid

class Pedido(models.Model):
    id_pedido = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sku = models.CharField(max_length=50)
    cantidad = models.IntegerField()
    estado = models.CharField(max_length=50, default="Por verificar")

    def __str__(self):
        return f"Pedido {self.id_pedido} - {self.sku}"

class Devolucion(models.Model):
    id_devolucion = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    motivo = models.TextField()
    fecha = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Devolución {self.id_devolucion} ({self.motivo})"

class Inventario(models.Model):
    sku = models.CharField(max_length=50, primary_key=True)
    stock = models.IntegerField(default=0)

    def actualizar_stock(self, qty):
        self.stock += qty
        self.save()
