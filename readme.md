# Sistema de Gestión para Restaurante (`restaurante_app`)

Aplicación desarrollada en **Python** orientada a consola, diseñada bajo los paradigmas de la **Programación Orientada a Objetos (POO)** y los principios **SOLID**. El sistema permite administrar de forma eficiente el catálogo unificado de productos y bebidas del restaurante, así como el registro de los clientes recurrentes.

## Información del Estudiante
**Nombre Completo:** Marco Julio Alcívar Chiriboga 
**Asignatura:** Programación Orientada a Objetos (Semana 8)
**Institución:** Universidad Estatal Amazónica

## Arquitectura y Estructura Modular

El proyecto se encuentra estrictamente modularizado para separar las responsabilidades de datos, lógica de negocio e interacción con el usuario:

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py          # Inicializador del paquete de modelos
│   ├── producto.py          # Clase base para la gestión de productos generales
│   ├── bebida.py            # Clase hija que hereda de Producto (Herencia y Polimorfismo)
│   └── cliente.py           # Clase independiente para representar a los clientes
│
├── servicios/
│   ├── __init__.py          # Inicializador del paquete de servicios
│   └── restaurante.py       # Capa de servicio encargada de las colecciones y reglas de negocio
│
├── main.py                  # Punto de arranque y menú interactivo por consola
└── README.md                # Documentación oficial del proyecto

Componentes y Principios Aplicados
1. Modelos de Datos (modelos/)
Producto (producto.py): Define la estructura base de los artículos del restaurante. Contiene atributos comunes como código, nombre, categoría y precio, además del método fundamental mostrar_informacion().

Bebida (bebida.py): Aplica herencia al extender de la clase Producto. Incorpora un atributo propio (tipo_envase) y aplica polimorfismo al sobrescribir mostrar_informacion() para complementar los datos heredados sin alterar la lógica general (Principio de Sustitución de Liskov).

Cliente (cliente.py): Modela la información personal del cliente (identificación, nombre y correo) manteniendo total independencia de la jerarquía de productos (Principio de Responsabilidad Única).

2. Capa de Servicios (servicios/)
Restaurante (restaurante.py): Actúa como el motor logístico de la aplicación. Administra una colección unificada de productos (donde conviven objetos tipo Producto y Bebida de manera transparente) y una lista independiente de clientes.

Incluye validaciones robustas para evitar duplicidad de códigos en productos/bebidas e identificaciones repetidas en los clientes.

3. Interfaz de Usuario (main.py)
Gestiona un bucle interactivo basado en consola impulsado por opciones numéricas (input()). Se encarga exclusivamente de capturar datos, instanciar objetos, invocar los métodos del servicio Restaurante y presentar los resultados formateados en pantalla.

Principios SOLID Implementados
S (Responsabilidad Única): Cada archivo y clase posee un propósito específico (las clases de modelos gestionan sus propios datos, el servicio administra colecciones y main.py maneja la interfaz).

O (Abierto/Cerrado): La clase Bebida amplía el comportamiento del sistema mediante herencia y polimorfismo sin necesidad de reescribir la lógica central del servicio.

L (Sustitución de Liskov): Los objetos de la clase derivada (Bebida) pueden utilizarse indistintamente en la colección de productos genéricos sin generar errores ni requerir validaciones repetitivas de tipo (isinstance).

# Semana 9
## Aplicacion de Estructuras de Datos 

| Estructura | Tipo en Python | Aplicacion en el Proyecto |
| **Listas** | list | Utilizadas para administrar las colecciones dinámicas de productos (`self.productos) y clientes (`self.clientes`). permiten realizar operaciones de registro, busqueda, actualizacion, eliminacion y listado.|
|**Tuplas** | `tuple` | Utilizadas para manejar informacion inmutable que debe mantenerse estable durante la ejecucion, como la tupla con la información general del negocio (nombre, RUC, direccion, teléfono) y las opciones fijas del menú.
| **Diccionarios** | `dict` | Utilizados para establecer relaciones de clave $\rigtarrow$ valor. Se aplica para mapear las opciones numéricas del menú interactivo con sus respectivas funciones de la interfaz de usuario. |
| **Conjuntos** | `set` | Utilizados para gestionar colecciones de elementos unicos sin duplicados. Se aplican en la funcion de obtencion de categorias para extraer y presentar unicamente las categorias unicas de los productosregistrados. | 

