
import csv

# =====================================
# PARTE 1 - VARIABLES Y TIPOS DE DATOS
# =====================================

nombre = "Pipetas Frontline"
precio = 1245.50
stock = 10
activo = True

print("Nombre:", nombre)
print("Precio:", precio)
print("Stock:", stock)
print("Activo:", activo)

# =====================================
# PARTE 2 - ESTRUCTURAS DE CONTROL
# =====================================

if activo and stock > 0:
    print(f"{nombre} está disponible.")
else:
    print("Producto no disponible.")


# =====================================
# PARTE 3 - LISTAS Y DICCIONARIOS
# =====================================

productos = [
    {
        "id": 1,
        "nombre": "Pipetas",
        "precio": 1245.5,
        "stock": 10,
        "activo": True
    },
    {
        "id": 2,
        "nombre": "Alimento Pro Plan",
        "precio": 7000.0,
        "stock": 0,
        "activo": True
    },
    {
        "id": 3,
        "nombre": "Juguete Masticable",
        "precio": 1800.0,
        "stock": 3,
        "activo": False
    }
]

print("\n=== PRODUCTOS DISPONIBLES ===")

for producto in productos:
    if producto["activo"] and producto["stock"] > 0:
        print(f'{producto["nombre"]} - ${producto["precio"]}')


# =====================================
# PARTE 4 - FUNCIONES
# =====================================

def agregar_producto(lista, nombre, precio, stock, activo):

    nuevo_id = max([p["id"] for p in lista], default=0) + 1

    producto = {
        "id": nuevo_id,
        "nombre": nombre,
        "precio": precio,
        "stock": stock,
        "activo": activo
    }

    lista.append(producto)

    print(f"Producto '{nombre}' agregado correctamente.")


# =====================================
# PARTE 5 - ARCHIVOS CSV
# =====================================

def guardar_productos(lista, archivo):

    with open(archivo, mode="w", newline="", encoding="utf-8") as f:

        campos = ["id", "nombre", "precio", "stock", "activo"]

        writer = csv.DictWriter(f, fieldnames=campos)

        writer.writeheader()
        writer.writerows(lista)

    print("Productos guardados correctamente.")


def leer_productos(archivo):

    try:
        with open(archivo, mode="r", encoding="utf-8") as f:

            reader = csv.DictReader(f)
            productos = list(reader)

            for p in productos:
                p["id"] = int(p["id"])
                p["precio"] = float(p["precio"])
                p["stock"] = int(p["stock"])
                p["activo"] = p["activo"].lower() == "true"

            return productos

    except FileNotFoundError:
        return []


# =====================================
# PARTE 6 - CLASES (POO)
# =====================================

class Producto:

    def __init__(self, id, nombre, precio, stock, activo):

        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.activo = activo

    def mostrar(self):

        print(f"{self.nombre} - ${self.precio} (Stock: {self.stock})")


# =====================================
# PRUEBAS DEL PROGRAMA
# =====================================

# Agregar un producto de prueba

agregar_producto(
    productos,
    "Collar para perros",
    2500.0,
    8,
    True
)

# Mostrar todos los productos

print("\n=== TODOS LOS PRODUCTOS ===")

for producto in productos:
    print(producto)


# Crear un objeto de la clase Producto

producto1 = Producto(
    1,
    "Pipetas Frontline",
    1245.50,
    10,
    True
)

print("\n=== CLASE PRODUCTO ===")
producto1.mostrar()


# Guardar productos en CSV

guardar_productos(productos, "productos.csv")


# Leer productos desde CSV

productos_leidos = leer_productos("productos.csv")

# =====================================
# FUNCION PARA MOSTRAR PRODUCTOS
# =====================================

def mostrar_productos(lista, disponibles=False):

    if disponibles:
        productos_mostrar = [
            p for p in lista
            if p["activo"] and p["stock"] > 0
        ]
    else:
        productos_mostrar = lista

    if not productos_mostrar:
        print("No hay productos para mostrar.")
        return

    print("\n=== LISTA DE PRODUCTOS ===")

    for p in productos_mostrar:
        print(
            f'ID: {p["id"]} | '
            f'{p["nombre"]} | '
            f'Precio: ${p["precio"]} | '
            f'Stock: {p["stock"]} | '
            f'Activo: {p["activo"]}'
        )


# =====================================
# FUNCION PARA MODIFICAR STOCK
# =====================================

def modificar_stock(lista):

    mostrar_productos(lista)

    try:
        id_prod = int(input("\nIngrese el ID del producto: "))
        nuevo_stock = int(input("Ingrese el nuevo stock: "))

        if nuevo_stock < 0:
            print("El stock no puede ser negativo.")
            return

        for p in lista:
            if p["id"] == id_prod:
                p["stock"] = nuevo_stock
                print("Stock actualizado correctamente.")
                return

        print("Producto no encontrado.")

    except ValueError:
        print("Error: ingrese valores numéricos válidos.")


# =====================================
# FUNCION PARA ELIMINAR PRODUCTO
# =====================================

def eliminar_producto(lista):

    mostrar_productos(lista)

    try:
        id_prod = int(input("\nIngrese el ID del producto a eliminar: "))

        for p in lista:
            if p["id"] == id_prod:

                if not p["activo"]:
                    print("El producto ya está inactivo.")
                    return

                p["activo"] = False

                print(f'Producto "{p["nombre"]}" dado de baja.')
                return

        print("Producto no encontrado.")

    except ValueError:
        print("Error: ID inválido.")


# =====================================
# FUNCION PARA AGREGAR PRODUCTO
# =====================================

def agregar_producto_menu(lista):

    try:
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))

        if not nombre.strip():
            print("El nombre no puede estar vacío.")
            return

        if precio < 0 or stock < 0:
            print("El precio y el stock no pueden ser negativos.")
            return

        agregar_producto(lista, nombre, precio, stock, True)

    except ValueError:
        print("Error: ingrese un precio y stock válidos.")


# =====================================
# MENU PRINCIPAL
# =====================================

def menu():

    print("\n==============================")
    print("     SISTEMA DE PRODUCTOS")
    print("==============================")
    print("1. Ver productos disponibles")
    print("2. Agregar producto")
    print("3. Modificar stock")
    print("4. Eliminar producto")
    print("5. Guardar y salir")
    print("==============================")


# =====================================
# FUNCION PRINCIPAL
# =====================================

def main():

    archivo = "productos.csv"

    # Cargar productos desde CSV
    lista_productos = leer_productos(archivo)

    # Si el archivo está vacío o no existe,
    # utilizar los productos iniciales.
    if not lista_productos:
        lista_productos = productos.copy()

    while True:

        menu()

        opcion = input("Elija una opción: ")

        if opcion == "1":

            mostrar_productos(lista_productos, disponibles=True)

        elif opcion == "2":

            agregar_producto_menu(lista_productos)

        elif opcion == "3":

            modificar_stock(lista_productos)

        elif opcion == "4":

            eliminar_producto(lista_productos)

        elif opcion == "5":

            guardar_productos(lista_productos, archivo)

            print("Datos guardados. Saliendo del sistema...")
            break

        else:

            print("Opción inválida. Intente nuevamente.")


# =====================================
# EJECUTAR PROGRAMA
# =====================================

if __name__ == "__main__":
    main()


print("\n=== PRODUCTOS LEÍDOS DEL CSV ===")

for p in productos_leidos:
    print(p)
