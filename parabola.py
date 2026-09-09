from manim import *
from numpy import *

config.verbosity = "WARNING"
config.background_color = "#1d2021"

colors = {
    "dark": "#1d2021",
    "light": "#eee7da",
    "blue": "#8ba4b0",
    "purple": "#bdbcf9",
    "pink": "#a292a3",
    "grey": "#9e9b93",
}

class Parabola(Scene):
    def construct(self):
        axes = Axes(
            x_range = [-8, 8],
            y_range = [-8, 8],
            axis_config={"color": colors["grey"]}
        )

        # y^2 = 4ax (a = 2)
        parabola = axes.plot_parametric_curve(
            lambda t: array([
                2 * t * t, # x = at^2
                2 * 2 * t, # y = 2at
            ]),
            t_range = [-2, 2],
            color = colors["purple"]
        )

        lines_data = [
            ([2, 4], [2, -4]),
            ([-2, 4], [-2, -4]),
        ]

        lines = VGroup()
        for start, end in lines_data:
            lines.add(
                Line(
                    start = axes.c2p(start),
                    end = axes.c2p(end),
                    color = colors["grey"]
                )
            )

        points_data = [
            ([0, 0], r"(0, 0)", LEFT + 1), # vertex
            ([2, 0], r"(a, 0)", UP),       # foci
            ([2, 4], r"(a, 2a)", UP),      # latus_rectum
            ([2, -4], r"(a, -2a)", DOWN),  # latus_rectum
            ([-2, 0], r"(-a, 0)", DOWN),   # directrix
        ]

        dots_and_labels = VGroup()
        for point, label, direction in points_data:
            dot = Dot(axes.c2p(point), color = colors["light"])
            label_text = MathTex(label, color = colors["blue"]).next_to(dot, direction)
            dots_and_labels.add(dot, label_text)

        braces = [
            ([0, 0], [2, 0], r"a", DOWN),    # focal length
            ([0, 0], [-2, 0], r"a", UP),     # directrix length
            ([3.3, 4], [3.3, -4], r"4a", RIGHT), # latus rectum length
            ([2, 0], [2, -4], r"2a", RIGHT), # latus rectum distance from axis
        ]

        braces_and_labels = VGroup()
        for start, end, label, direction in braces:
            brace = BraceBetweenPoints(
                axes.c2p(start),
                axes.c2p(end),
                direction = direction,
                color = colors["grey"]
            )
            label_text = MathTex(label, color = colors["pink"]).next_to(brace, direction)
            braces_and_labels.add(brace, label_text)

        self.add(
            axes,
            parabola,
            lines,
            dots_and_labels,
            braces_and_labels,
        )
