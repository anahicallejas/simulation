"""
Módulo Simulations:
- classes/: Contiene Vehicle, Truck, Car (cada una en su archivo)
- controller.py: SimulationController (lógica de simulación)
"""

from .classes import Vehicle, Truck, Car
from .controller import SimulationController

__all__ = ["Vehicle", "Truck", "Car", "SimulationController"]
