"""
Módulo classes: Contiene todas las clases de vehículos.

Exports:
- Vehicle: Clase base abstracta
- Truck: Camión con MRU
- Car: Auto con MRUV
"""

from .vehicle import Vehicle
from .truck import Truck
from .car import Car

__all__ = ["Vehicle", "Truck", "Car"]
