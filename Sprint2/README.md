INSTRUCCIONES PARA USAR EL PROGRAMA

Configuración e inicialización del entorno: 

----------------------------------------------------------------------------------------------------

¿Como poblar la base de datos?

1. Ubicarse en la raiz del proyecto /Sprint2:

2. Ejecutar el siguiente comando:

    python populate_db.py 

3. Debe aparecer un mensaje exitoso con datos aleatorios de pedidos, devoluciones y stock.

----------------------------------------------------------------------------------------------------

¿Como limpiar la base de datos?

1. Ubicarse en la raiz del proyecto /Sprint2:

2. Ejecutar el siguiente comando:

    python clear_db.py

3. Debe aparecer un mensaje exitoso que notifique que la base de datos fue limpiada.

----------------------------------------------------------------------------------------------------

¿Cómo verificar que la base de datos este poblada al iniciar el servidor?

1. Ejecutar el siguiente comando para abrir el shell de Django: 

    python manage.py shell

2. Ejecutar dentro del shell el siguiente contenido: 

from devoluciones.models import Pedido, Devolucion, Inventario

print("Pedidos:", Pedido.objects.count())
print("Devoluciones:", Devolucion.objects.count())
print("Inventarios:", Inventario.objects.count())

3. Si se ven registros mayores a 0 significa que la base de datos efectivamente esta poblada.

4. Para salir del shell, ejecutar el siguiente comando:

    exit()

----------------------------------------------------------------------------------------------------

¿Como crear una nueva devolución?

1. En la terminal ejecutar el siguiente comando para correr el servidor

    python manage.py runserver

2. Abrir una consola de Powershell y ejecutar el siguiente comando:

Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/devolucion/" `
-Method POST `
-Headers @{ "Content-Type" = "application/json" } `
-Body '{"pedido_id": "<id_pedido>", "motivo": "Producto defectuoso"}'

3. El campo id_pedido debe reemplazarse por el ID de un pedido ya existente en la base de datos.

4. Para buscar los pedidos existentes en la base de datos, correr el siguiente comando en el shell de Django: 

from devoluciones.models import Pedido
for p in Pedido.objects.all():
    print(p.id_pedido, p.sku, p.cantidad)

5. El anterior comando imprimirá todos los pedidos existentes en la base de datos. 

----------------------------------------------------------------------------------------------------



