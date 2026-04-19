from manim import *
from .vehicle import Vehicle


class Car(Vehicle):

    def create_mobject(self):
        scale = 0.02  # mismo que controller

        width = self.length * scale * 5
        height = 0.1  # más bajo que el camión

        # 🚗 Cuerpo principal
        body = Rectangle(
            width=width,
            height=height,
            fill_color=BLUE_D,
            fill_opacity=0.9,
            stroke_color=BLACK,
            stroke_width=1,
        )

        # 🚗 Cabina (parte superior)
        cabin = Rectangle(
            width=width * 0.5,
            height=height * 0.6,
            fill_color=BLUE,
            fill_opacity=0.9,
            stroke_width=0,
        )
        cabin.move_to(body.get_center() + UP * (height * 1))

        # 🪟 Ventana
        window = Rectangle(
            width=width * 0.25,
            height=height * 0.3,
            fill_color=BLUE_A,
            fill_opacity=0.8,
            stroke_width=0,
        )
        window.move_to(cabin.get_center())

        # 🛞 Ruedas proporcionales
        wheel_radius = height * 0.3

        def create_wheel():
            outer = Circle(
                radius=wheel_radius,
                fill_color=BLACK,
                fill_opacity=1,
                stroke_width=1,
                stroke_color=WHITE,
            )
            inner = Circle(
                radius=wheel_radius * 0.4,
                fill_color=GREY,
                fill_opacity=1,
                stroke_width=1,
                stroke_color=WHITE,
            )
            return VGroup(outer, inner)

        # 📏 Posiciones relativas (CLAVE)
        bottom_y = body.get_bottom()[1]

        wheel_left = create_wheel().move_to(
            body.get_left() + RIGHT * (width * 0.25) + DOWN * wheel_radius
        )

        wheel_right = create_wheel().move_to(
            body.get_right() + LEFT * (width * 0.25) + DOWN * wheel_radius
        )

        wheels = VGroup(wheel_left, wheel_right)

        # 📦 Agrupar todo
        car = VGroup(body, cabin, window, wheels)

        self.mobject = car
        return self.mobject
