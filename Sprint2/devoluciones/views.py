from django.shortcuts import render
from django.http import JsonResponse
from django.views import View
import json
from .services import ServicioDevoluciones

class ProcesarDevolucionView(View):
    def post(self, request):
        data = json.loads(request.body.decode("utf-8"))
        pedido_id = data.get("pedido_id")
        motivo = data.get("motivo")

        try:
            devolucion = ServicioDevoluciones.procesar_devolucion(pedido_id, motivo)
            return JsonResponse({
                "status": "ok",
                "id_devolucion": str(devolucion.id_devolucion)
            })
        except Exception as e:
            return JsonResponse({"status": "error", "mensaje": str(e)}, status=400)
