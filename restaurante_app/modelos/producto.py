class Producto:
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostrar_informacion(self) -> str:
        return f"Código: {self.codigo}, Nombre: {self.nombre}, Categoría: {self.categoria}, Precio: {self.precio}"
    