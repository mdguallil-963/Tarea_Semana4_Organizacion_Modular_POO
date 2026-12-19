    # Clase que representa un cliente del restaurante


class Cliente:
    """Modelo para los clientes registrados en el sistema."""

    def __init__(self, nombre, cedula, telefono):
        """Constructor que inicializa los datos básicos del cliente."""
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono

    def actualizar_telefono(self, nuevo_telefono):
        """Permite modificar el número telefónico del cliente."""
        self.telefono = nuevo_telefono

    def __str__(self):
        """Devuelve una representación en texto del cliente."""
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Tel: {self.telefono}"