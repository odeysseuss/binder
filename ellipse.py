from manim import *
from numpy import *

config.verbosity = "WARNING"
config.background_color = "#111111"

colors = {
    "dark": "#1d2021",
    "light": "#eee7da",
    "blue": "#8ba4b0",
    "purple": "#bdbcf9",
    "pink": "#a292a3",
    "grey": "#9e9b93",
}

class Ellipse(Scene):
    def construct(self):
        axes = Axes()
        axes.color= colors["grey"]

        ellipse = axes.plot_parametric_curve(
            lambda t: array([
                4 * cos(t), # x = a cos(t)
                2 * sin(t), # y = a sin(t)
            ]),
            t_range = [0, 2 * PI],
            color = colors["purple"]
        )

        lines_data = [
            ([3, 1.3], [3, -1.3]),   # latus rectum
            ([-3, 1.3], [-3, -1.3]), # latus rectum
            ([5, 1.5], [5, -1.5]),   # directrix
            ([-5, 1.5], [-5, -1.5]), # directrix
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
            ([0, 0], r"(0, 0)", UP),                      # center
            ([4, 0], r"(a, 0)", DOWN),                    # vertex_point
            ([-4, 0], r"(-a, 0)", DOWN),                  # vertex_point
            ([0, 2], r"(0, b)", UP),                      # vertex_point
            ([0, -2], r"(0, -b)", DOWN),                  # vertex_point
            ([3, 0], r"(ae, 0)", UP),                     # foci
            ([-3, 0], r"(-ae, 0)", UP),                   # foci
            ([5, 0], r"(\frac{a}{e}, 0)", RIGHT),         # directrix
            ([-5, 0], r"(-\frac{a}{e}, 0)", LEFT),        # directrix
            ([3, 1.3], r"(ae, \frac{b^2}{a})", UP),       # latus rectum
            ([3, -1.3], r"(ae, -\frac{b^2}{a})", DOWN),   # latus rectum
            ([-3, 1.3], r"(-ae, \frac{b^2}{a})", UP),     # latus rectum
            ([-3, -1.3], r"(-ae, -\frac{b^2}{a})", DOWN), # latus rectum
        ]

        dots_and_labels = VGroup()
        for point, label, direction in points_data:
            dot = Dot(axes.c2p(point), color = colors["light"])
            label_text = MathTex(label, color = colors["blue"]).next_to(dot, direction)
            dots_and_labels.add(dot, label_text)

        braces = [
            ([0, 0], [-4, 0], r"a", UP),                       # major axis length
            ([0, 0], [0, -2], r"b", RIGHT),                    # minor axis length
            ([-3, 0], [-3, -1.3], r"\frac{b^2}{a}", RIGHT),    # latus rectum distance from axis
            # ([-2, 1.3], [-2, -1.3], r"\frac{2b^2}{a}", RIGHT), # latus rectum length
            ([0, 0], [3, 0], r"ae", UP),                       # focal length
            ([0, 0], [5, 0], r"\frac{a}{e}", DOWN)             # directrix length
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
            ellipse,
            lines,
            dots_and_labels,
            braces_and_labels,
        )
