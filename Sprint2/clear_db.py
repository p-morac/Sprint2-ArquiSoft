import os
import django

# Configurar Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "provesiwms.settings")
django.setup()

from devoluciones.models import Pedido, Devolucion, Inventario

def clear_db():
    print("Borrando devoluciones...")
    Devolucion.objects.all().delete()
    
    print("Borrando pedidos...")
    Pedido.objects.all().delete()
    
    print("Borrando inventario...")
    Inventario.objects.all().delete()
    
    print("✅ Base de datos limpiada.")

if __name__ == "__main__":
    clear_db()
