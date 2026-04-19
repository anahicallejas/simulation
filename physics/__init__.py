"""
Módulo de Physics: Contiene funciones para cálculos de cinemática.
Organiza la lógica de física de manera independiente del código de visualización.
"""

from .kinematics import (
    calculate_position,
    calculate_velocity,
    calculate_time_to_overtake,
)

__all__ = [
    "calculate_position",
    "calculate_velocity",
    "calculate_time_to_overtake",
]
