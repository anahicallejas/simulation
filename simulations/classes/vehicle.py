"""
Clase base: Vehicle

Define la interfaz común para todos los vehículos.
"""


class Vehicle:
    """
    Clase base abstracta para vehículos en la simulación.

    Responsabilidades:
    - Almacenar propiedades (velocidad, aceleración, longitud)
    - Proveer interfaz para crear geometría
    - Proveer métodos para actualizar posición
    """

    def __init__(self, length: float, velocity: float, acceleration: float = 0):
        """
        Args:
            length: Longitud en metros
            velocity: Velocidad inicial en m/s
            acceleration: Aceleración en m/s²
        """
        self.length = length
        self.velocity = velocity
        self.acceleration = acceleration
        self.mobject = None  # Objeto Manim
        self.velocity_label = None

    def create_mobject(self):
        """
        Crear la representación visual.

        Debe implementarse en subclases.
        """
        raise NotImplementedError("Subclases deben implementar create_mobject()")

    def set_position(self, x: float, y: float):
        """Coloca el vehículo en posición (x, y)."""
        if self.mobject:
            self.mobject.set_x(x)
            self.mobject.set_y(y)

    def update_velocity_label(self, new_velocity: float):
        """Actualiza etiqueta de velocidad."""
        if self.velocity_label:
            self.velocity_label.set_text(f"v = {new_velocity:.1f} m/s")
