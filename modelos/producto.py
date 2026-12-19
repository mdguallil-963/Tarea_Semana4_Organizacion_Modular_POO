    # Clase que representa un producto (plato o bebida) del restaurante


class Producto:
    """Modelo para los productos disponibles en el menú del restaurante."""

    def __init__(self, nombre, categoria, precio, disponible=True):
        """Constructor que inicializa los atributos del producto."""
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, estado):
        """Actualiza si el producto está disponible o agotado."""
        self.disponible = estado

    def __str__(self):
        """Devuelve una representación en texto del producto."""
        estado_texto = "Disponible" if self.disponible else "Agotado"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} [{estado_texto}]"