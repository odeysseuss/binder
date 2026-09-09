from manim import *
from numpy import *

config.verbosity = "WARNING"

class DrawParabola(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi = 1.5 * PI / 4, theta = PI / 4)

        axes = ThreeDAxes(
            x_range = [-10, 10],
            y_range = [0, 10],
            z_range = [-10, 10],
            x_length = 6,
            y_length = 4,
            z_length = 6,
        )

        revolution_tracker = ValueTracker(0.0001)

        parabola = always_redraw(
            lambda: axes.plot_parametric_curve(
                lambda t: array([
                    t * cos(revolution_tracker.get_value() * TAU),
                    t * t,
                    t * sin(revolution_tracker.get_value() * TAU),
                ]),
                t_range = [0, 3],
                color = BLUE,
            )
        )

        paraboloid = always_redraw(
            lambda: Surface(
                lambda u, v: axes.c2p(
                    u * cos(v * revolution_tracker.get_value()),
                    u * u,
                    u * sin(v * revolution_tracker.get_value()),
                ),
                u_range = [0, 3],
                v_range = [0, TAU],
                stroke_color = BLUE,
                fill_color = BLUE,
                fill_opacity = 0.5,
                resolution = (30, 30),
            )
        )

        self.add(axes)
        self.play(
            Create(parabola),
            run_time = 2.0,
        )

        self.add(paraboloid)
        self.play(
            revolution_tracker.animate.set_value(1.0),
            run_time = 3.0,
        )
