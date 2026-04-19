from manim import *
from .vehicle import Vehicle


class Truck(Vehicle):

    def create_mobject(self):
        scale = 0.02  # mismo que controller

        trailer_width = self.length * scale * 2
        cabin_width = self.length * scale * 0.7
        height = 0.5  # más bajo → se ve mejor

        # 🚛 Remolque
        trailer = Rectangle(
            width=trailer_width,
            height=height,
            fill_color=GREY_D,
            fill_opacity=0.9,
            stroke_color=BLACK,
            stroke_width=2,
        )

        # 🚚 Cabina
        cabin = Rectangle(
            width=cabin_width,
            height=height * 0.8,
            fill_color=BLUE_D,
            fill_opacity=0.9,
            stroke_color=BLACK,
            stroke_width=2,
        )
        cabin.next_to(trailer, RIGHT, buff=0, aligned_edge=DOWN)

        # 🪟 Ventana proporcional
        window = Rectangle(
            width=cabin_width * 0.3,
            height=height * 0.3,
            fill_color=BLUE_A,
            fill_opacity=0.8,
            stroke_width=0,
        )
        window.move_to(cabin.get_center() + UP * 0.05)

        # 🛞 Radio proporcional
        wheel_radius = height * 0.2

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

        # 📏 posiciones RELATIVAS (clave)
        bottom_y = trailer.get_bottom()[1]

        w1 = create_wheel().move_to(
            trailer.get_left() + RIGHT * (trailer_width * 0.3) + DOWN * height * 0.5
        )
        w2 = create_wheel().move_to(
            trailer.get_left() + RIGHT * (trailer_width * 0.7) + DOWN * height * 0.5
        )

        cabin_wheel = create_wheel().move_to(cabin.get_center() + DOWN * (height * 0.4))

        wheels = VGroup(w1, w2, cabin_wheel)

        # 🔗 unión
        connector = Line(
            trailer.get_right(),
            cabin.get_left(),
            stroke_color=WHITE,
            stroke_width=2,
        )

        truck = VGroup(trailer, cabin, window, wheels, connector)

        self.mobject = truck
        return self.mobject
