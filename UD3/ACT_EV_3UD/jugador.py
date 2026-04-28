# jugador.py
# Módulo que gestiona el estado del jugador: vida, inventario y nombre.

class Jugador:
    """Representa al jugador con su nombre, vida e inventario."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.vida = 100
        self.inventario = []

    def esta_vivo(self):
        """Devuelve True si el jugador tiene vida mayor que 0."""
        return self.vida > 0

    def recibir_danio(self, cantidad):
        """Reduce la vida del jugador. No baja de 0."""
        self.vida = max(0, self.vida - cantidad)

    def curar(self, cantidad):
        """Aumenta la vida del jugador. No supera 100."""
        self.vida = min(100, self.vida + cantidad)

    def agregar_objeto(self, objeto):
        """Añade un objeto al inventario si no lo tiene ya."""
        if objeto not in self.inventario:
            self.inventario.append(objeto)

    def tiene_objeto(self, objeto):
        """Comprueba si el jugador lleva un objeto concreto."""
        return objeto in self.inventario

    def mostrar_estado(self):
        """Devuelve una cadena con el estado actual del jugador."""
        inventario_str = ", ".join(self.inventario) if self.inventario else "vacío"
        return f"❤️  Vida: {self.vida}  |  🎒 Inventario: {inventario_str}"
