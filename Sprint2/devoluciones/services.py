from .models import Pedido, Devolucion, Inventario
from django.utils import timezone

class ManejadorInventarios:
    @staticmethod
    def actualizar_stock(sku, qty):
        inv, _ = Inventario.objects.get_or_create(sku=sku)
        inv.actualizar_stock(qty)
        print(f"Inventario actualizado: {sku} +{qty}")

class ManejadorPedidos:
    @staticmethod
    def obtener_pedido(pedido_id):
        return Pedido.objects.get(id_pedido=pedido_id)

class ManejadorPagos:
    @staticmethod
    def verificar_pago(pedido):
        print(f"Pago verificado para pedido {pedido.id_pedido}")
        return True

class ManejadorDespachos:
    @staticmethod
    def registrar_reubicacion(pedido_id, bodega):
        print(f"Pedido {pedido_id} reubicado en {bodega}")

class ManejadorInteroperabilidad:
    @staticmethod
    def notificar_sistemas(msg):
        print(f"ERP notificado: {msg}")
        print(f"Prestashop notificado: {msg}")

class ServicioDevoluciones:
    @staticmethod
    def procesar_devolucion(pedido_id, motivo):
        pedido = ManejadorPedidos.obtener_pedido(pedido_id)

        devolucion = Devolucion.objects.create(
            pedido=pedido, motivo=motivo, fecha=timezone.now()
        )

        ManejadorInventarios.actualizar_stock(pedido.sku, pedido.cantidad)

        if ManejadorPagos.verificar_pago(pedido):
            print(f"Reembolso autorizado para pedido {pedido.id_pedido}")

        ManejadorDespachos.registrar_reubicacion(pedido.id_pedido, "Bodega Central")
        ManejadorInteroperabilidad.notificar_sistemas(
            f"Devolución {devolucion.id_devolucion} procesada"
        )

        return devolucion
