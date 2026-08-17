class cliente:
    def __init__(self, identificacion: str, nombre: str, apellido: str, correo: str) -> None:
        self.identificacion = identificacion
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo

    def mostrar_informacion(self) -> str:
        return f"Identificación: {self.identificacion}, Nombre: {self.nombre}, Apellido: {self.apellido}, Correo: {self.correo}"