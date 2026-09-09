from manim import *
from numpy import *

config.verbosity = "WARNING"

class MyScene(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-4 * PI, 4 * PI, PI / 4],
            y_range=[-2, 2, 1],
        )

        x_tracker = ValueTracker(-4 * PI)

        graph = always_redraw(
            lambda: axes.plot(
                lambda x: sin(x),
                x_range=[-4 * PI, x_tracker.get_value()],
                color=BLUE,
            )
        )

        pos_area = always_redraw(
            lambda: axes.get_area(
                axes.plot(
                    lambda x: maximum(0, sin(x)),
                    x_range=[-4 * PI, x_tracker.get_value()],
                ),
                x_range=[-4 * PI, x_tracker.get_value()],
                color=BLUE,
            )
        )

        neg_area = always_redraw(
            lambda: axes.get_area(
                axes.plot(
                    lambda x: minimum(0, sin(x)),
                    x_range=[-4 * PI, x_tracker.get_value()],
                ),
                x_range=[-4 * PI, x_tracker.get_value()],
                color=RED,
            )
        )

        self.add(axes, graph, pos_area, neg_area)

        self.play(
            x_tracker.animate.set_value(4 * PI),
            run_time=3.0,
            rate_func=linear,
        )

