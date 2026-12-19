# Servicio principal que gestiona las operaciones del restaurante


class Restaurante:
    """Administra los productos y clientes del restaurante."""

    def __init__(self, nombre):
        """Inicializa el restaurante con listas vacías de productos y clientes."""
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Registra un nuevo objeto Producto en el restaurante."""
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        """Registra un nuevo objeto Cliente en el restaurante."""
        self.clientes.append(cliente)

    def mostrar_productos(self):
        """Muestra en consola todos los productos registrados."""
        print(f"\n--- Productos de {self.nombre} ---")
        if not self.productos:
            print("No hay productos registrados.")
        for producto in self.productos:
            print(f"• {producto}")

    def mostrar_clientes(self):
        """Muestra en consola todos los clientes registrados."""
        print(f"\n--- Clientes registrados en {self.nombre} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
        for cliente in self.clientes:
            print(f"• {cliente}")
                
    def calcular_total(self):
        """Suma y devuelve el precio total de todos los productos registrados."""
        return sum(producto.precio for producto in self.productos)            