from typing import List, Self
from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import cliente

class Restaurante:
    def __init__(self) -> None:
        self.productos: List[Producto] = []
        self.clientes: List[cliente] = []
        
        #TUPLA: Informacion estable del sistema
        # (Nombre, RUC/Identificacion, Dirección, Teléfono)
        self.informacion_general: tuple[str, str, str, str] = ( # type: ignore
            "Restaurante El Buen Sabor",
            "0704640804001",
            "Av. Sixto Duran Ballen y Quito",
            "0991476301"
        )
    
    def registrar_producto(self, producto: Producto) -> bool:
        for p in self.productos:
            if p.codigo == producto.codigo:
                return False  # Producto ya existe
        self.productos.append(producto)
        return True

    def obtener_informacion_general(self) -> tuple[str, str, str, str]:
        return self.informacion_general
    
    

