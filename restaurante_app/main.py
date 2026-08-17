
from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import cliente

def registrar_producto_ui(sistema: Restaurante) -> None:
    print("\n--- Registrar Producto ---")
    codigo = input("Ingrese el código del producto: ").strip()
    nombre = input("Ingrese el nombre del producto: ").strip()
    categoria = input("Ingrese la categoría del producto: ").strip()
    try:
        precio = float(input("Ingrese el precio del producto: ").strip())
        nuevo_producto = Producto(codigo, nombre, categoria, precio)
        if sistema.registrar_producto(nuevo_producto):
            print(f"Producto '{nombre}' registrado exitosamente.")
        else:
            print("Error al registrar el producto.")
    except ValueError:
        print("Error: Por favor, ingrese un precio válido.")
        
def buscar_producto_ui(sistema: Restaurante) -> None:
    print("\n--- Buscar Producto ---")
    codigo = input("Ingrese el código del producto a buscar: ").strip()
    producto = sistema.buscar_producto(codigo)
    if producto:
        print(f"Producto encontrado: {producto.nombre}, Precio: {producto.precio}, Categoría: {producto.categoria}")
    else:
        print("Producto no encontrado.")

def actualizar_producto_ui(sistema: Restaurante) -> None:
    print("\n--- Actualizar Producto ---")
    codigo = input("Ingrese el código del producto a actualizar: ").strip()
    producto = sistema.buscar_producto(codigo)
    
    if producto:
        print(f"Producto actual: {producto.nombre} | categoría: {producto.categoria} | Precio: {producto.precio}")
        nuevo_nombre = input("Ingrese el nuevo nombre (dejar en blanco para no cambiar): ").strip()
        nueva_categoria = input("Ingrese la nueva categoría (dejar en blanco para no cambiar): ").strip()
        try:
            nuevo_precio = input("Ingrese el nuevo precio (dejar en blanco para no cambiar): ").strip()
            if sistema.actualizar_producto(codigo, nuevo_nombre or producto.nombre, nueva_categoria or producto.categoria, float(nuevo_precio) if nuevo_precio else producto.precio):
                print(f"Producto '{producto.nombre}' actualizado exitosamente.")
            else:
                print("Error al actualizar el producto.")
        except ValueError:
            print("Error: Por favor, ingrese un precio válido.")
    else:
        print("Producto no encontrado.")

        if nuevo_nombre:
            producto.nombre = nuevo_nombre
        if nueva_categoria:
            producto.categoria = nueva_categoria
        if nuevo_precio:
            try:
                producto.precio = float(nuevo_precio)
            except ValueError:
                print("Error: Por favor, ingrese un precio válido.")

        if sistema.actualizar_producto(codigo, producto.nombre, producto.categoria, producto.precio):
            print(f"Producto '{producto.nombre}' actualizado exitosamente.")
        else:
            print("Error al actualizar el producto.")

def eliminar_producto_ui(sistema: Restaurante) -> None:
    print("\n--- Eliminar Producto ---")
    codigo = input("Ingrese el código del producto a eliminar: ").strip()
    if sistema.eliminar_producto(codigo):
        print("Producto eliminado exitosamente.")
    else:
        print("Producto no encontrado.")

def listar_productos_ui(sistema: Restaurante) -> None:
    print("\n--- Listar Productos ---")
    productos = sistema.listar_productos()
    if productos:
        for producto in productos:
            print(f"- {producto.nombre}: ${producto.precio} ({producto.categoria})")
    else:
        print("No hay productos registrados.")

def registrar_cliente_ui(sistema: Restaurante) -> None:
    print("\n--- Registrar Cliente ---")
    codigo = input("Ingrese el código del cliente: ").strip()
    nombre = input("Ingrese el nombre del cliente: ").strip()
    email = input("Ingrese el email del cliente: ").strip()
    telefono = input("Ingrese el teléfono del cliente: ").strip()

    nuevo_cliente = cliente(codigo, nombre, email, telefono)
    if sistema.registrar_cliente(nuevo_cliente):
        print(f"Cliente '{nombre}' registrado exitosamente.")
    else:
        print("Error al registrar el cliente.")

def listar_clientes_ui(sistema: Restaurante) -> None:
    print("\n--- Listar Clientes ---")
    clientes = sistema.listar_clientes()
    if clientes:
        for cliente in clientes:
            print(f"- {cliente.nombre}: {cliente.email} ({cliente.telefono})")
    else:
        print("No hay clientes registrados.")

def mostrar_categorias_ui(sistema: Restaurante) -> None:
    print("\n--- Mostrar Categorías ---")
    categorias = sistema.obtener_categorias()
    if categorias:
        for categoria in categorias:
            print(f"- {categoria}")
    else:
        print("No hay categorías registradas.")

def mostrar_menu(sistema: Restaurante) -> None:
    #Desempaquetamos la tupla de información general del restaurante
    nombre, ruc, direccion, telefono = Restaurante().obtener_informacion_general()
    
    print("\n===============================================")
    print(f"     {nombre.upper()}")
    print(f"     RUC: {ruc} | Tel: {telefono}")
    print(f"     Dirección: {direccion}")
    print("================================================")
    print("1. Registrar producto")
    print("2. Buscar producto")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Listar productos")
    print("6. Registrar cliente")
    print("7. Listar clientes")
    print("8. Mostrar categorias")
    print("9. Salir")
    print("===============================================")

def ejecutar_menu() -> None:
    sistema = Restaurante()
    while True:
        mostrar_menu(sistema)
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            registrar_producto_ui(sistema)
        elif opcion == "2":
            buscar_producto_ui(sistema)
        elif opcion == "3":
            actualizar_producto_ui(sistema)
        elif opcion == "4":
            eliminar_producto_ui(sistema)
        elif opcion == "5":
            listar_productos_ui(sistema)
        elif opcion == "6":
            registrar_cliente_ui(sistema)
        elif opcion == "7":
            listar_clientes_ui(sistema)
        elif opcion == "8":
            mostrar_categorias_ui(sistema)
        elif opcion == "9":
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")
            
if __name__ == "__main__":
    ejecutar_menu()
    