# Tarea Semana 4: Organización Modular de un Proyecto Python (Sistema de Restaurante)

**Estudiante:** María Gualli  
**Asignatura:** Programación Orientada a Objetos  

## 1. Descripción general de la actividad
Sistema básico de gestión para un restaurante (**"El Buen Sabor"**) desarrollado en Python aplicando Programación Orientada a Objetos (POO) y **organización modular**. El proyecto divide el código en carpetas independientes (`modelos` y `servicios`) conectadas mediante importaciones con el archivo principal (`main.py`).

El programa permite:
* Ingresar productos de forma interactiva desde la consola (`input`).
* Registrar clientes y gestionar sus datos.
* Mostrar el listado completo de productos (con su precio y disponibilidad) y el **valor total** de todos los productos registrados.

## 2. Estructura del proyecto
```text
restaurante_app/
├── modelos/
│   ├── producto.py      # Entidad que representa los platos o bebidas
│   └── cliente.py       # Entidad que representa a los clientes
├── servicios/
│   └── restaurante.py   # Lógica de gestión, almacenamiento y cálculo total
├── main.py              # Punto de ejecución e ingreso de datos por consola
└── README.md            # Documentación del proyecto