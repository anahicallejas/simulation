"""
SIMULACIÓN: Auto Rebasando Camión

Ejecución:
    manim main.py OvertakingSimulation -pql

ARQUITECTURA:
- physics/kinematics.py: Cálculos de MRU y MRUV
- simulations/vehicles.py: Clases Vehicle, Truck, Car
- simulations/controller.py: Lógica de simulación
- main.py: Escena Manim (visualización)

BUENAS PRÁCTICAS:
- Separación de responsabilidades
- Abstracción mediante clases
- Código reutilizable
"""

import sys
from pathlib import Path

# Configurar path para imports
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from manim import *
from simulations import Truck, Car, SimulationController


class OvertakingSimulation(Scene):
    """
    Escena Manim: Simulación del rebase del auto al camión.

    Responsabilidades:
    - Crear y posicionar objetos visuales
    - Configurar updaters
    - Ejecutar animación

    Control de lógica delegado a SimulationController.
    """

    def construct(self):
        """Construye la escena."""
        # Cambiar fondo a blanco
        self.camera.background_color = WHITE

        # Crear controlador (gestiona toda la lógica)
        self.controller = SimulationController()

        # Crear valor animable
        self.time_tracker = ValueTracker(0)

        # Setup
        self._create_ui()
        self._create_vehicles()
        self._setup_updaters()

        # Ejecutar
        self._run()

    def _create_ui(self):
        """Título y panel de datos."""
        # Ecuaciones
        eq_title = Text("ECUACIONES", font_size=11, color=GREEN, weight=BOLD)
        eq_title.to_corner(DOWN + LEFT).shift([0.5, 1.0, 0])
        self.add(eq_title)

        eq1 = Text("MRU: x = v·t", font_size=10, color=RED)
        eq1.to_corner(DOWN + LEFT).shift([0.5, 0.5, 0])
        self.add(eq1)

        eq2 = Text("MRUV: x = x₀ + v₀·t + ½a·t²", font_size=10, color=BLUE_C)
        eq2.to_corner(DOWN + LEFT).shift([0.5, 0.0, 0])
        self.add(eq2)

        # Cielo (parte superior)
        sky = Rectangle(
            width=16,
            height=10,
            fill_color="#87CEEB",  # Celeste cielo
            fill_opacity=1,
            stroke_color="#87CEEB",
            stroke_width=0,
        )
        sky.move_to([0, 3, 0])
        self.add(sky)

        # Pasto (parte inferior)
        grass = Rectangle(
            width=16,
            height=7,
            fill_color="#90EE90",  # Verde lechuga
            fill_opacity=1,
            stroke_color="#90EE90",
            stroke_width=0,
        )
        grass.move_to([0, -2.5, 0])
        self.add(grass)

        # Carretera realista
        # Fondo negro de la avenida
        road_background = Rectangle(
            width=16,  # Ancho total de -8 a 8
            height=2.0,  # Altura de 2 unidades
            fill_color=BLACK,
            fill_opacity=0.95,
            stroke_color=BLACK,
            stroke_width=0,
        )
        road_background.move_to([0, 0.3, 0])
        self.add(road_background)

        # Línea blanca central (divisoria de carriles)
        center_line = DashedLine(
            start=[-8, 0.3, 0],
            end=[8, 0.3, 0],
            color=WHITE,
            stroke_width=3,
            dash_length=0.4,
        )
        self.add(center_line)

        # Líneas blancas de los bordes de la carretera
        top_edge = Line(
            start=[-8, 1.3, 0],
            end=[8, 1.3, 0],
            color=WHITE,
            stroke_width=4,
        )
        self.add(top_edge)

        bottom_edge = Line(
            start=[-8, -0.7, 0],
            end=[8, -0.7, 0],
            color=WHITE,
            stroke_width=4,
        )
        self.add(bottom_edge)

        # Título (al final para que aparezca encima de todo)
        title = Text(
            "SIMULACION AUTO REBASANDO A CAMION",
            font_size=32,
            color=RED,
            weight=BOLD,
        )
        title.move_to([0, 3.5, 0])  # Centrado horizontalmente, arriba
        self.add(title)

        # Tabla de datos (parte inferior) - Construida manualmente
        table_group = VGroup()

        # Header
        headers = [
            "Dato",
            "Camión (v=ctte)",
            "Auto (a=ctte)",
        ]
        header_texts = [
            Text(h, font_size=13, color="#000000", weight=BOLD) for h in headers
        ]
        header_row = VGroup(*header_texts).arrange(RIGHT, buff=0.8)

        # Filas de datos
        data_rows = [
            ["Velocidad Inicial", "20.0 m/s", "20.0 m/s"],
            ["Aceleración", "0 m/s²", "0.6 m/s²"],
            ["Longitud", "21.0 m", "4.5 m"],
            ["Posición Final", "362.2 m", "392.7 m"],
            ["Velocidad Final", "20.0 m/s", "29.5 m/s"],
        ]

        all_rows = [header_row]
        for row_data in data_rows:
            row_texts = [
                Text(cell, font_size=13, color="#1a1a1a", weight=BOLD)
                for cell in row_data
            ]
            row = VGroup(*row_texts).arrange(RIGHT, buff=0.8)
            all_rows.append(row)

        # Agrupar todas las filas verticalmente
        table_group = VGroup(*all_rows).arrange(DOWN, buff=0.2)
        table_group.scale(0.9)
        table_group.move_to([0, -2.7, 0])  # Centrado en la parte inferior

        self.add(table_group)

    def _create_vehicles(self):
        """Crea camión y auto."""
        # Camión
        self.truck = Truck(
            length=self.controller.TRUCK_LENGTH,
            velocity=self.controller.TRUCK_VELOCITY,
        )

        truck_mobject = self.truck.create_mobject()

        # Posición correcta (carril)
        LANE_Y = 1.2
        truck_mobject.move_to([0, LANE_Y, 0])

        self.truck.mobject = truck_mobject
        self.add(truck_mobject)

        # Etiquetas dinámicas del camión
        def truck_position_label():
            t = self.time_tracker.get_value()
            pos = self.controller.get_truck_position(t)
            label = Text(
                f"x = {pos:.1f} m",
                font_size=12,
                color="#660000",
                weight=BOLD,
            )
            label.next_to(self.truck.mobject, UP, buff=0.15)
            return label

        def truck_velocity_label():
            v = self.controller.TRUCK_VELOCITY
            label = Text(
                f"v = {v:.1f} m/s",
                font_size=12,
                color="#660000",
                weight=BOLD,
            )
            label.next_to(self.truck.mobject, DOWN, buff=0.15)
            return label

        truck_pos_label = always_redraw(truck_position_label)
        truck_vel_label = always_redraw(truck_velocity_label)
        self.add(truck_pos_label)
        self.add(truck_vel_label)

        # Vector de velocidad del camión (naranja, tamaño constante)
        def truck_velocity_vector():
            # Tamaño constante: 0.6 unidades (proporcional a 20 m/s)
            arrow_length = 0.6
            arrow = Arrow(
                start=self.truck.mobject.get_center(),
                end=self.truck.mobject.get_center() + RIGHT * arrow_length,
                color=ORANGE,
                stroke_width=3,
                tip_length=0.15,
            )
            return arrow

        truck_vector = always_redraw(truck_velocity_vector)
        self.add(truck_vector)

        # Auto
        self.car = Car(
            length=self.controller.AUTO_LENGTH,
            velocity=self.controller.AUTO_INITIAL_VELOCITY,
            acceleration=self.controller.AUTO_ACCELERATION,
        )
        car_mobject = self.car.create_mobject()
        car_mobject.set_y(0.5 - 0.6)  # Carril inferior
        car_mobject.set_x(
            -(self.controller.INITIAL_SEPARATION + self.controller.AUTO_LENGTH / 2)
            * self.controller.SCALE_FACTOR
        )
        self.car.mobject = car_mobject
        self.add(car_mobject)

        # Etiquetas dinámicas del auto
        def car_position_label():
            t = self.time_tracker.get_value()
            pos = self.controller.get_car_position(t)
            label = Text(
                f"x = {pos:.1f} m",
                font_size=12,
                color="#003366",
                weight=BOLD,
            )
            label.next_to(self.car.mobject, DOWN, buff=0.15)
            return label

        def car_velocity_label():
            t = self.time_tracker.get_value()
            v = self.controller.get_car_velocity(t)
            label = Text(
                f"v = {v:.1f} m/s",
                font_size=12,
                color="#003366",
                weight=BOLD,
            )
            label.next_to(self.car.mobject, UP, buff=0.15)
            return label

        car_pos_label = always_redraw(car_position_label)
        car_vel_label = always_redraw(car_velocity_label)
        self.add(car_pos_label)
        self.add(car_vel_label)

        # Vector de velocidad del auto (verde, tamaño proporcional a velocidad)
        def car_velocity_vector():
            t = self.time_tracker.get_value()
            v = self.controller.get_car_velocity(t)
            # Escalar: 0.03 unidades por m/s (20 m/s = 0.6, 29.5 m/s = 0.885)
            arrow_length = (v - self.controller.AUTO_INITIAL_VELOCITY) * 0.03 + 0.6
            arrow = Arrow(
                start=self.car.mobject.get_center(),
                end=self.car.mobject.get_center() + RIGHT * arrow_length,
                color=GREEN,
                stroke_width=3,
                tip_length=0.15,
            )
            return arrow

        car_vector = always_redraw(car_velocity_vector)
        self.add(car_vector)

    def _setup_updaters(self):
        """Configura updaters para animación dinámica."""

        def update_truck(obj):
            t = self.time_tracker.get_value()
            x = self.controller.get_truck_screen_x(t)
            self.truck.mobject.set_x(x)

        def update_car(obj):
            t = self.time_tracker.get_value()
            x = self.controller.get_car_screen_x(t)
            self.car.mobject.set_x(x)

        # Agregar updaters
        self.truck.mobject.add_updater(update_truck)
        self.car.mobject.add_updater(update_car)

    def _create_graphs(self):
        """Crea gráficas dinámicas de posición y velocidad vs tiempo."""

        # ===== GRÁFICA 1: POSICIÓN vs TIEMPO =====
        axes_x = Axes(
            x_range=[0, self.controller.total_time, 2],
            y_range=[0, 450, 50],
            x_length=5,
            y_length=4,
            axis_config={"color": BLACK, "stroke_width": 2},
            tips=False,
        )

        # Etiquetas para los ejes X
        t_label = Text("t (s)", font_size=12, color=BLACK)
        t_label.next_to(axes_x.x_axis, DOWN, buff=0.2)
        x_label = Text("x (m)", font_size=12, color=BLACK)
        x_label.next_to(axes_x.y_axis, LEFT, buff=0.2)

        # Gráfica del camión (MRU - recta)
        truck_curve = axes_x.plot(
            lambda t: self.controller.get_truck_position(t),
            color=RED,
            stroke_width=3,
        )

        # Gráfica del auto (MRUV - parábola)
        car_curve = axes_x.plot(
            lambda t: self.controller.get_car_position(t),
            color=BLUE,
            stroke_width=3,
        )

        # Puntos dinámicos en X vs T
        truck_point_x = always_redraw(
            lambda: Dot(
                point=axes_x.coords_to_point(
                    self.time_tracker.get_value(),
                    self.controller.get_truck_position(self.time_tracker.get_value()),
                ),
                color=RED,
                radius=0.08,
            )
        )

        car_point_x = always_redraw(
            lambda: Dot(
                point=axes_x.coords_to_point(
                    self.time_tracker.get_value(),
                    self.controller.get_car_position(self.time_tracker.get_value()),
                ),
                color=BLUE,
                radius=0.08,
            )
        )

        # ===== GRÁFICA 2: VELOCIDAD vs TIEMPO =====
        axes_v = Axes(
            x_range=[0, self.controller.total_time, 2],
            y_range=[19, 30, 2],
            x_length=5,
            y_length=4,
            axis_config={"color": BLACK, "stroke_width": 2},
            tips=False,
        )

        # Etiquetas para los ejes V
        t_label_v = Text("t (s)", font_size=12, color=BLACK)
        t_label_v.next_to(axes_v.x_axis, DOWN, buff=0.2)
        v_label = Text("v (m/s)", font_size=12, color=BLACK)
        v_label.next_to(axes_v.y_axis, LEFT, buff=0.2)

        # Gráfica velocidad del camión (MRU - recta horizontal)
        truck_vel_curve = axes_v.plot(
            lambda t: self.controller.TRUCK_VELOCITY,
            color=RED,
            stroke_width=3,
        )

        # Gráfica velocidad del auto (MRUV - recta ascendente)
        car_vel_curve = axes_v.plot(
            lambda t: self.controller.get_car_velocity(t),
            color=BLUE,
            stroke_width=3,
        )

        # Puntos dinámicos en V vs T
        truck_point_v = always_redraw(
            lambda: Dot(
                point=axes_v.coords_to_point(
                    self.time_tracker.get_value(), self.controller.TRUCK_VELOCITY
                ),
                color=RED,
                radius=0.08,
            )
        )

        car_point_v = always_redraw(
            lambda: Dot(
                point=axes_v.coords_to_point(
                    self.time_tracker.get_value(),
                    self.controller.get_car_velocity(self.time_tracker.get_value()),
                ),
                color=BLUE,
                radius=0.08,
            )
        )

        # Agrupar gráficas y posicionar
        graph_x = VGroup(
            axes_x, truck_curve, car_curve, truck_point_x, car_point_x, t_label, x_label
        ).scale(0.7)
        graph_v = VGroup(
            axes_v,
            truck_vel_curve,
            car_vel_curve,
            truck_point_v,
            car_point_v,
            t_label_v,
            v_label,
        ).scale(0.7)

        graphs_group = VGroup(graph_x, graph_v).arrange(RIGHT, buff=1.5)
        graphs_group.move_to(ORIGIN)

        return graphs_group, truck_point_x, car_point_x, truck_point_v, car_point_v

    def _run(self):
        """Ejecuta la animación."""
        self.play(
            self.time_tracker.animate.set_value(self.controller.total_time),
            rate_func=linear,
            run_time=self.controller.total_time * 0.5,
        )

        self.wait(0.5)

        result = Text(
            f"✓ Rebase completado en {self.controller.total_time:.1f}s",
            font_size=18,
            color=GREEN,
        )
        result.to_edge(DOWN)

        self.play(Write(result))
        self.wait(1.5)

        # Limpiar pantalla
        self.clear()

        # Título para las gráficas
        graph_title = Text(
            "GRÁFICAS: ANÁLISIS DINÁMICO",
            font_size=32,
            color=RED,
            weight=BOLD,
        )
        graph_title.move_to([0, 3.5, 0])
        self.add(graph_title)

        # Crear gráficas con puntos dinámicos
        graphs_group, truck_point_x, car_point_x, truck_point_v, car_point_v = (
            self._create_graphs()
        )

        # Etiquetas de líneas
        truck_label = Text("Camión (MRU)", font_size=12, color=RED, weight=BOLD)
        car_label = Text("Auto (MRUV)", font_size=12, color=BLUE, weight=BOLD)
        legend = VGroup(truck_label, car_label).arrange(DOWN, buff=0.3)
        legend.to_corner(UP + RIGHT).shift([-1, -1, 0])

        self.add(graphs_group)
        self.add(legend)

        # Crear updater para animar el time_tracker durante las gráficas
        self.play(
            self.time_tracker.animate.set_value(0),
            rate_func=linear,
            run_time=0.1,
        )

        self.play(
            self.time_tracker.animate.set_value(self.controller.total_time),
            rate_func=linear,
            run_time=self.controller.total_time * 0.5,
        )

        self.wait(2)
