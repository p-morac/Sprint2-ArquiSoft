from django.urls import path
from .views import ProcesarDevolucionView

urlpatterns = [
    path("devolucion/", ProcesarDevolucionView.as_view(), name="procesar_devolucion"),
]
