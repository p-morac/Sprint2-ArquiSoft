from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.db import transaction
from django.core.exceptions import ValidationError
from django.utils.dateparse import parse_datetime
import json
import uuid

from .models import Pedido, Inventario, Devolucion
from .services import ServicioDevoluciones

@method_decorator(csrf_exempt, name="dispatch")
class ProcesarDevolucionView(View):
    def post(self, request):
        try:
            # Intentar decodificar el JSON
            try:
                data = json.loads(request.body.decode("utf-8"))
            except json.JSONDecodeError:
                return JsonResponse({"status": "error", "mensaje": "JSON inválido"}, status=400)

            # Validación de campos obligatorios
            pedido_id = data.get("pedido_id")
            motivo = data.get("motivo")
            if not pedido_id or not motivo:
                return JsonResponse({"status": "error", "mensaje": "Faltan campos obligatorios"}, status=400)

            # Validación de UUID
            try:
                pedido_uuid = uuid.UUID(pedido_id)
            except ValueError:
                return JsonResponse({"status": "error", "mensaje": "pedido_id no es un UUID válido"}, status=400)

            # Verificar que el pedido existe
            pedido = get_object_or_404(Pedido, id_pedido=pedido_uuid)

            # Transacción atómica para evitar inconsistencias
            with transaction.atomic():
                # Procesar la devolución usando tu servicio
                devolucion = ServicioDevoluciones.procesar_devolucion(pedido_id, motivo)

                # Actualizar inventario automáticamente
                inventario, created = Inventario.objects.get_or_create(sku=pedido.sku)
                inventario.stock += pedido.cantidad
                inventario.save()

            return JsonResponse({
                "status": "ok",
                "id_devolucion": str(devolucion.id_devolucion)
            })

        except Exception as e:
            # Captura cualquier fallo no previsto y devuelve mensaje
            return JsonResponse({"status": "error", "mensaje": str(e)}, status=500)
