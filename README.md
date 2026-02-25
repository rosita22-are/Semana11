# Documentación del Sistema
1️⃣ Uso de Colecciones para la Gestión del Inventario

El programa utiliza diferentes colecciones de Python para gestionar eficientemente los productos del inventario.

🔹 Diccionario

La colección principal utilizada es un diccionario, el cual almacena los productos de la siguiente forma:

self.productos = {}

En este diccionario:

Clave (key): ID del producto

Valor (value): Objeto de la clase Producto

Ejemplo conceptual:

{
    "001": Producto(...),
    "002": Producto(...)
}
¿Por qué se utilizó un diccionario?

Se eligió un diccionario porque permite:

Búsqueda rápida por ID (tiempo constante O(1))

Eliminación eficiente de productos

Actualización directa sin recorrer listas

Organización clara de los datos

Esto mejora el rendimiento del sistema cuando el inventario crece.

🔹 Lista

Se utiliza una lista al momento de guardar los datos en el archivo:

datos = [producto.to_dict() for producto in self.productos.values()]

La lista almacena todos los productos convertidos en diccionarios antes de guardarlos en el archivo JSON.

Se usa porque el formato JSON trabaja naturalmente con listas y diccionarios.

🔹 Diccionarios Internos

Cada producto se convierte en un diccionario antes de guardarse:

{
    "id": "001",
    "nombre": "Laptop",
    "cantidad": 5,
    "precio": 800
}

Esto permite que los datos puedan serializarse correctamente en formato JSON.

2️⃣ Implementación del Almacenamiento en Archivos

El sistema implementa almacenamiento persistente utilizando archivos en formato JSON, lo que permite conservar la información incluso después de cerrar el programa.

🔹 Escritura (Guardar Inventario)

Para guardar los datos se utiliza:

json.dump(datos, archivo, indent=4)

Proceso:

Se convierten los objetos Producto en diccionarios.

Se almacenan dentro de una lista.

Se guardan en un archivo llamado inventario.json.

El parámetro indent=4 mejora la legibilidad del archivo.

Este proceso se conoce como serialización, ya que convierte objetos en un formato que puede almacenarse en un archivo.

🔹 Lectura (Cargar Inventario)

Para recuperar la información se utiliza:

datos = json.load(archivo)

Proceso:

Se abre el archivo en modo lectura.

Se convierte el contenido JSON en una lista de diccionarios.

Se reconstruyen los objetos Producto.

Se almacenan nuevamente en el diccionario del inventario.

Este proceso se conoce como deserialización, ya que convierte los datos del archivo nuevamente en objetos del programa.

3️⃣ Ventajas del Método Implementado

Permite persistencia de datos.

Evita pérdida de información al cerrar el programa.

Facilita la manipulación estructurada del inventario.

Mejora la eficiencia mediante el uso de diccionarios.

Código modular y organizado mediante Programación Orientada a Objetos.

🎯 Conclusión

El sistema combina Programación Orientada a Objetos con el uso eficiente de colecciones (principalmente diccionarios y listas) para garantizar rapidez en las operaciones del inventario. Además, implementa almacenamiento persistente mediante archivos JSON, permitiendo que la información se conserve entre ejecuciones del programa.
