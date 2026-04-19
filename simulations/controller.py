"""
Controlador de simulación: Gestiona la lógica, datos y updaters.

Responsabilidades:
- Calcular posiciones y velocidades
- Manejar updaters
- Gestionar estado de la simulación
"""

from physics.kinematics import (
    calculate_position,
    calculate_velocity,
    calculate_time_to_overtake,
)


class SimulationController:
    """
    Controla la lógica de la simulación del rebase.

    Separa la lógica de física de la visualización.
    """

    # Constantes de física
    TRUCK_VELOCITY = 20.0  # m/s
    TRUCK_LENGTH = 21.0  # m
    AUTO_INITIAL_VELOCITY = 20.0  # m/s
    AUTO_ACCELERATION = 0.6  # m/s²
    AUTO_LENGTH = 4.5  # m
    INITIAL_SEPARATION = 24.0  # m
    SCALE_FACTOR = 0.02  # factor de visualización

    def __init__(self):
        """Inicializa el controlador."""
        self.total_time = self._calculate_total_time()
        self.current_time = 0.0

    def _calculate_total_time(self) -> float:
        """Calcula tiempo total de rebase usando la función de kinematics."""
        return calculate_time_to_overtake(
            self.INITIAL_SEPARATION,
            self.TRUCK_LENGTH,
            self.AUTO_LENGTH,
            self.AUTO_INITIAL_VELOCITY,
            self.TRUCK_VELOCITY,
            self.AUTO_ACCELERATION,
        )

    def get_truck_position(self, t: float) -> float:
        """Posición del camión en metros a tiempo t."""
        return calculate_position(0, self.TRUCK_VELOCITY, t)

    def get_car_position(self, t: float) -> float:
        """Posición del auto en metros a tiempo t."""
        initial_pos = -(self.INITIAL_SEPARATION + self.AUTO_LENGTH / 2)
        return calculate_position(
            initial_pos,
            self.AUTO_INITIAL_VELOCITY,
            t,
            self.AUTO_ACCELERATION,
        )

    def get_car_velocity(self, t: float) -> float:
        """Velocidad del auto en m/s a tiempo t."""
        return calculate_velocity(
            self.AUTO_INITIAL_VELOCITY,
            t,
            self.AUTO_ACCELERATION,
        )

    def get_truck_screen_x(self, t: float) -> float:
        """Posición X en pantalla del camión."""
        return self.get_truck_position(t) * self.SCALE_FACTOR

    def get_car_screen_x(self, t: float) -> float:
        """Posición X en pantalla del auto."""
        return self.get_car_position(t) * self.SCALE_FACTOR

    def is_overtaking_complete(self, t: float) -> bool:
        """Verifica si el rebase está completo."""
        return t >= self.total_time

    def get_status(self, t: float) -> str:
        """Retorna estado actual de la simulación."""
        if self.is_overtaking_complete(t):
            return "¡Completado!"
        return "Rebasando..."
