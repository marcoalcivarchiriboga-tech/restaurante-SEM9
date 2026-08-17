from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tipo_de_envase: str) -> None:
        super().__init__(codigo, nombre, categoria, precio)
        self.tipo_de_envase = str = tipo_de_envase
        
    def mostrar_informacion(self) -> str:
        info_base = super().mostrar_informacion()
        return f"{info_base}, Tipo de envase: {self.tipo_de_envase}"
    