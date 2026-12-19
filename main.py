# Punto de entrada principal del sistema de gestión de restaurante

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Crear el servicio principal (el restaurante)
    mi_restaurante = Restaurante("El Buen Sabor")

    print(f"=== Registro de Productos - {mi_restaurante.nombre} ===")

    # 2. Permitir ingresar productos desde la consola
    while True:
        nombre = input("\nIngrese el nombre del producto: ")
        categoria = input("Ingrese la categoría (ej. Plato Fuerte, Bebida): ")
        precio = float(input("Ingrese el precio ($): "))

        # Creamos el objeto Producto con los datos ingresados y lo agregamos
        nuevo_producto = Producto(nombre, categoria, precio)
        mi_restaurante.agregar_producto(nuevo_producto)
        print(f"-> '{nombre}' agregado correctamente.")

        continuar = input("¿Desea agregar otro producto? (s/n): ").lower()
        if continuar != "s":
            break

    # 3. Crear y registrar clientes (también puedes pedirlos por consola si deseas)
    cliente1 = Cliente("María Gualli", "1712345678", "0991234567")
    cliente2 = Cliente("Carlos Pérez", "1798765432", "0987654321")
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # 4. Mostrar la información organizada en consola
    mi_restaurante.mostrar_productos()
    total = mi_restaurante.calcular_total()
    print(f"Total de los productos registrados: ${total:.2f}")
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()