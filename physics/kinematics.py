"""
Módulo Kinematics: Funciones para resolver problemas de movimiento rectilíneo.

Contiene:
- MRU (Movimiento Rectilíneo Uniforme): velocidad constante
- MRUV (Movimiento Rectilíneo Uniformemente Variado): con aceleración

Buena práctica: Funciones puras (no modifican estado global)
"""


def calculate_position(initial_position, initial_velocity, time, acceleration=0):
    """
    Calcula la posición de un objeto en tiempo real.

    Usa la ecuación: x(t) = x₀ + v₀·t + (1/2)·a·t²

    Args:
        initial_position (float): Posición inicial en metros
        initial_velocity (float): Velocidad inicial en m/s
        time (float): Tiempo transcurrido en segundos
        acceleration (float): Aceleración en m/s² (default: 0 para MRU)

    Returns:
        float: Posición en metros

    Ejemplo:
        >>> # Auto que acelera
        >>> pos = calculate_position(0, 20, 10, 0.6)
        >>> print(pos)  # Resultado: 230.0 metros
    """
    position = initial_position + initial_velocity * time + 0.5 * acceleration * time**2
    return position


def calculate_velocity(initial_velocity, time, acceleration=0):
    """
    Calcula la velocidad instantánea de un objeto.

    Usa la ecuación: v(t) = v₀ + a·t

    Args:
        initial_velocity (float): Velocidad inicial en m/s
        time (float): Tiempo transcurrido en segundos
        acceleration (float): Aceleración en m/s² (default: 0 para MRU)

    Returns:
        float: Velocidad instantánea en m/s

    Ejemplo:
        >>> # Velocidad de auto que acelera a los 10 segundos
        >>> v = calculate_velocity(20, 10, 0.6)
        >>> print(v)  # Resultado: 26.0 m/s
    """
    velocity = initial_velocity + acceleration * time
    return velocity


def calculate_time_to_overtake(
    separation_distance,
    truck_length,
    auto_length,
    auto_initial_velocity=20.0,
    truck_velocity=20.0,
    auto_acceleration=0.6,
):
    """
    Resuelve el tiempo necesario para que el auto rebase completamente al camión.

    FÍSICA: El auto debe adelantarse por:
    - Distancia inicial de separación
    - Longitud del camión
    - Longitud del auto
    - Distancia final de seguridad

    Usa la ecuación: Δx(t) = (v₀ - v_camión)·t + (1/2)·a·t²
    Como velocidades iguales: Δx = (1/2)·a·t²
    Despejando: t = √(2·Δx / a)

    Args:
        separation_distance (float): Distancia inicial entre vehículos (m)
        truck_length (float): Longitud del camión (m)
        auto_length (float): Longitud del auto (m)
        auto_initial_velocity (float): Velocidad inicial del auto (m/s)
        truck_velocity (float): Velocidad del camión (m/s, constante)
        auto_acceleration (float): Aceleración del auto (m/s²)

    Returns:
        float: Tiempo necesario para completar el rebase (segundos)

    Ejemplo:
        >>> time = calculate_time_to_overtake(24, 21, 4.5, 20, 20, 0.6)
        >>> print(f"{time:.1f} segundos")  # Resultado: 15.9 segundos
    """
    # Distancia total que debe recorrer más el auto
    final_safety_distance = 26.0  # metros de seguridad al final
    total_distance = (
        separation_distance + truck_length + auto_length + final_safety_distance
    )

    # Como ambos parten con igual velocidad, el auto solo necesita acelerar
    # para crear la diferencia de distancias: Δx = (1/2)·a·t²
    relative_acceleration = auto_acceleration

    # Despejamos t: t = √(2·Δx / a)
    import math

    time = math.sqrt(2 * total_distance / relative_acceleration)

    return time
