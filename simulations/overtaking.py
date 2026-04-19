"""
⚠️ ARCHIVO OBSOLETO - Refactorizado a:
- simulations/vehicles.py (Clases Truck, Car)
- simulations/controller.py (Lógica SimulationController)
- main.py (Escena Manim)

Este archivo se mantiene vacío para compatibilidad.
"""

# ============== CONSTANTES ==============
# Datos del camión
TRUCK_VELOCITY = 20.0  # m/s
TRUCK_LENGTH = 21.0  # m

# Datos del auto
AUTO_INITIAL_VELOCITY = 20.0  # m/s
AUTO_ACCELERATION = 0.6  # m/s²
AUTO_LENGTH = 4.5  # m

# Distancias
INITIAL_SEPARATION = 24.0  # m (auto detrás del camión)
FINAL_SEPARATION = 26.0  # m (auto adelante del camión)

# Parámetros de visualización
SCALE_FACTOR = 0.02  # Factor para escalar distancias a la pantalla (50m → 1 unidad)
ROAD_HEIGHT = 2.0  # Altura de cada carril en la pantalla


class OvertakingSimulation(Scene):
    """
    Simula el rebase de un auto a un camión con gráficas en tiempo real.

    Muestra:
    1. Animación del auto y camión en la carretera
    2. Gráficas dinámicas de posición vs tiempo
    3. Gráficas dinámicas de velocidad vs tiempo
    4. Valores instantáneos actualizados en tiempo real
    """

    def construct(self):
        """Método principal que construye la escena."""
        # Calcular tiempo total de rebase
        self.total_time = calculate_time_to_overtake(
            INITIAL_SEPARATION,
            TRUCK_LENGTH,
            AUTO_LENGTH,
            AUTO_INITIAL_VELOCITY,
            TRUCK_VELOCITY,
            AUTO_ACCELERATION,
        )

        # Crear componentes de la escena
        self._setup_road()
        self._setup_vehicles()
        self._setup_info_panel()
        self._setup_graphs()

        # Ejecutar la simulación
        self._run_simulation()

    def _setup_road(self):
        """Configura la carretera (líneas divisorias)."""
        # Línea divisoria central
        road_line = DashedLine(
            start=[-7, ROAD_HEIGHT, 0],
            end=[7, ROAD_HEIGHT, 0],
            dash_length=0.3,
            color=YELLOW,
        )
        self.add(road_line)

        # Etiquetas de carriles
        truck_label = Text("Camión", font_size=20, color=WHITE).next_to(
            [-7.5, ROAD_HEIGHT + 1, 0], UP
        )
        auto_label = Text("Auto", font_size=20, color=WHITE).next_to(
            [-7.5, ROAD_HEIGHT - 1, 0], UP
        )
        self.add(truck_label, auto_label)

    def _setup_vehicles(self):
        """Crea los vehículos como rectángulos."""
        # Camión (rectángulo gris)
        self.truck = Rectangle(
            width=TRUCK_LENGTH * SCALE_FACTOR,
            height=0.6,
            fill_color=GRAY,
            fill_opacity=0.7,
            stroke_color=WHITE,
        )
        self.truck.set_y(ROAD_HEIGHT)
        self.truck.set_x(0)  # Posición inicial

        # Auto (rectángulo azul)
        self.auto = Rectangle(
            width=AUTO_LENGTH * SCALE_FACTOR,
            height=0.5,
            fill_color=BLUE,
            fill_opacity=0.8,
            stroke_color=WHITE,
        )
        self.auto.set_y(ROAD_HEIGHT - ROAD_HEIGHT)  # Carril inferior
        # Auto comienza 24m atrás del camión (en unidades de pantalla)
        self.auto.set_x(-(INITIAL_SEPARATION + AUTO_LENGTH / 2) * SCALE_FACTOR)

        self.add(self.truck, self.auto)

    def _setup_info_panel(self):
        """Crea el panel de información con valores en tiempo real."""
        # Título
        title = Text("Simulación: Auto Rebasando Camión", font_size=24, color=YELLOW)
        title.to_corner(UP + LEFT).shift([0.5, -0.3, 0])
        self.add(title)

        # Panel de texto para valores dinámicos
        self.info_panel = VGroup()
        self.info_texts = {}

        info_data = [
            ("tiempo", "t = 0.0 s"),
            ("auto_pos", "x_auto = 0.0 m"),
            ("auto_vel", "v_auto = 20.0 m/s"),
            ("truck_pos", "x_camión = 0.0 m"),
            ("status", "Estado: Iniciando..."),
        ]

        y_pos = 3.5
        for key, text in info_data:
            text_obj = Text(text, font_size=16, color=WHITE)
            text_obj.to_corner(UP + RIGHT).shift([-0.5, -y_pos - 0.5, 0])
            self.info_texts[key] = text_obj
            self.info_panel.add(text_obj)
            y_pos -= 0.5

        self.add(self.info_panel)

    def _setup_graphs(self):
        """Crea las gráficas de x vs t y v vs t."""
        # Para esta versión inicial, crearemos placeholders
        # En versiones futuras, se pueden agregar gráficas dinámicas

        graph_title = Text(
            "(Gráficas dinámicas: próxima versión)", font_size=12, color=GRAY
        )
        graph_title.to_corner(DOWN + RIGHT).shift([-1, 0.5, 0])
        self.add(graph_title)

    def _run_simulation(self):
        """Ejecuta la animación principal del rebase."""
        # Simular la animación con updates
        for frame in range(int(self.total_time * 20)):  # 20 fps
            t = frame / 20.0

            # Calcular posiciones reales (en metros)
            truck_pos_meters = calculate_position(0, TRUCK_VELOCITY, t)
            auto_pos_meters = calculate_position(
                -INITIAL_SEPARATION - AUTO_LENGTH / 2,
                AUTO_INITIAL_VELOCITY,
                t,
                AUTO_ACCELERATION,
            )

            # Convertir a coordenadas de pantalla
            truck_screen_x = truck_pos_meters * SCALE_FACTOR
            auto_screen_x = auto_pos_meters * SCALE_FACTOR

            # Actualizar posiciones visuales
            self.truck.set_x(truck_screen_x)
            self.auto.set_x(auto_screen_x)

            # Calcular velocidades
            auto_velocity = calculate_velocity(
                AUTO_INITIAL_VELOCITY, t, AUTO_ACCELERATION
            )

            # Actualizar panel de información
            self.info_texts["tiempo"].set_text(f"t = {t:.1f} s")
            self.info_texts["auto_pos"].set_text(f"x_auto = {auto_pos_meters:.1f} m")
            self.info_texts["auto_vel"].set_text(f"v_auto = {auto_velocity:.1f} m/s")
            self.info_texts["truck_pos"].set_text(
                f"x_camión = {truck_pos_meters:.1f} m"
            )

            # Determinar estado
            if t < self.total_time:
                status = "Estado: Rebasando..."
                status_color = YELLOW
            else:
                status = "Estado: ¡Rebase completado!"
                status_color = GREEN

            self.info_texts["status"].set_text(status)
            self.info_texts["status"].set_color(status_color)

            self.wait(0.05)

        # Pausa final mostrando resultado
        self.wait(1)

        # Mostrar resultado final
        result_text = (
            VGroup(
                Text("RESULTADOS FINALES", font_size=20, color=GREEN),
                Text(f"Tiempo: {self.total_time:.1f} s", font_size=16),
                Text(
                    f"Distancia auto: {calculate_position(-INITIAL_SEPARATION - AUTO_LENGTH/2, AUTO_INITIAL_VELOCITY, self.total_time, AUTO_ACCELERATION):.1f} m",
                    font_size=16,
                ),
                Text(
                    f"Velocidad final: {calculate_velocity(AUTO_INITIAL_VELOCITY, self.total_time, AUTO_ACCELERATION):.1f} m/s",
                    font_size=16,
                ),
            )
            .arrange(DOWN)
            .to_edge(DOWN)
        )

        self.add(result_text)
        self.wait(2)
