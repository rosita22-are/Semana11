import json
import os


# ==========================
# CLASE PRODUCTO
# ==========================
class Producto:
    """
    Representa un producto dentro del inventario.
    """

    def __init__(self, id_producto, nombre, cantidad, precio):
        self._id = id_producto
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # Métodos GET
    def get_id(self):
        return self._id

    def get_nombre(self):
        return self._nombre

    def get_cantidad(self):
        return self._cantidad

    def get_precio(self):
        return self._precio

    # Métodos SET
    def set_nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre

    def set_cantidad(self, nueva_cantidad):
        self._cantidad = nueva_cantidad

    def set_precio(self, nuevo_precio):
        self._precio = nuevo_precio

    # Convertir objeto a diccionario (para guardar en archivo)
    def to_dict(self):
        return {
            "id": self._id,
            "nombre": self._nombre,
            "cantidad": self._cantidad,
            "precio": self._precio
        }

    # Crear objeto desde diccionario (para cargar desde archivo)
    @staticmethod
    def from_dict(data):
        return Producto(
            data["id"],
            data["nombre"],
            data["cantidad"],
            data["precio"]
        )

    def __str__(self):
        return f"ID: {self._id} | Nombre: {self._nombre} | Cantidad: {self._cantidad} | Precio: ${self._precio:.2f}"


# ==========================
# CLASE INVENTARIO
# ==========================
class Inventario:
    """
    Gestiona la colección de productos usando un diccionario.
    """

    def __init__(self):
        # Diccionario para búsqueda rápida por ID
        self.productos = {}  # {id: Producto}

    # Añadir producto
    def añadir_producto(self, producto):
        if producto.get_id() in self.productos:
            print(" Error: Ya existe un producto con ese ID.")
        else:
            self.productos[producto.get_id()] = producto
            print(" Producto añadido correctamente.")

    # Eliminar producto
    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            print(" Producto eliminado correctamente.")
        else:
            print(" Error: Producto no encontrado.")

    # Actualizar producto
    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.productos:
            if cantidad is not None:
                self.productos[id_producto].set_cantidad(cantidad)
            if precio is not None:
                self.productos[id_producto].set_precio(precio)
            print(" Producto actualizado correctamente.")
        else:
            print(" Error: Producto no encontrado.")

    # Buscar por nombre
    def buscar_por_nombre(self, nombre):
        encontrados = [
            producto for producto in self.productos.values()
            if nombre.lower() in producto.get_nombre().lower()
        ]

        if encontrados:
            print("\n Productos encontrados:")
            for producto in encontrados:
                print(producto)
        else:
            print(" No se encontraron productos con ese nombre.")

    # Mostrar todos
    def mostrar_todos(self):
        if self.productos:
            print("\n INVENTARIO COMPLETO:")
            for producto in self.productos.values():
                print(producto)
        else:
            print(" El inventario está vacío.")

    # Guardar en archivo
    def guardar_en_archivo(self, archivo):
        with open(archivo, "w") as f:
            datos = [producto.to_dict() for producto in self.productos.values()]
            json.dump(datos, f, indent=4)
        print("✔ Inventario guardado correctamente.")

    # Cargar desde archivo
    def cargar_desde_archivo(self, archivo):
        if os.path.exists(archivo):
            with open(archivo, "r") as f:
                datos = json.load(f)
                for item in datos:
                    producto = Producto.from_dict(item)
                    self.productos[producto.get_id()] = producto
            print(" Inventario cargado correctamente.")
        else:
            print("No existe archivo previo. Se iniciará inventario vacío.")


# ==========================
# MENÚ INTERACTIVO
# ==========================
def menu():
    inventario = Inventario()
    archivo = "inventario.json"
    inventario.cargar_desde_archivo(archivo)

    while True:
        print("\n===== SISTEMA DE INVENTARIO =====")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto por nombre")
        print("5. Mostrar todos los productos")
        print("6. Guardar inventario")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                id_producto = input("ID del producto: ")
                nombre = input("Nombre: ")
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))

                producto = Producto(id_producto, nombre, cantidad, precio)
                inventario.añadir_producto(producto)
            except ValueError:
                print("⚠ Error: Cantidad debe ser entero y precio decimal.")

        elif opcion == "2":
            id_producto = input("ID del producto a eliminar: ")
            inventario.eliminar_producto(id_producto)

        elif opcion == "3":
            id_producto = input("ID del producto a actualizar: ")
            try:
                cantidad = input("Nueva cantidad (Enter para omitir): ")
                precio = input("Nuevo precio (Enter para omitir): ")

                cantidad = int(cantidad) if cantidad else None
                precio = float(precio) if precio else None

                inventario.actualizar_producto(id_producto, cantidad, precio)
            except ValueError:
                print("⚠ Error en los datos ingresados.")

        elif opcion == "4":
            nombre = input("Nombre a buscar: ")
            inventario.buscar_por_nombre(nombre)

        elif opcion == "5":
            inventario.mostrar_todos()

        elif opcion == "6":
            inventario.guardar_en_archivo(archivo)

        elif opcion == "7":
            inventario.guardar_en_archivo(archivo)
            print(" Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


# Ejecutar programa
if __name__ == "__main__":
    menu()