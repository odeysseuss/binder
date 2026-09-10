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

class Hyperbola(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-10, 10],
            y_range=[-6, 6],
            axis_config={"color": colors["grey"]}
        )

        right_branch = axes.plot_parametric_curve(
            lambda t: array([
                4 * (1 / cos(t)),
                2 * tan(t),
            ]),
            t_range=[-PI / 3, PI / 3],
            color=colors["purple"]
        )

        left_branch = axes.plot_parametric_curve(
            lambda t: array([
                -4 * (1 / cos(t)),
                2 * tan(t),
            ]),
            t_range=[-PI / 3, PI / 3],
            color=colors["purple"]
        )

        hyperbola = VGroup(right_branch, left_branch)

        lines_data = [
            ([-10, -5], [10, 5 ]),     # asymptote
            ([-10, 5 ], [10, -5 ]),    # asymptote
            ([6, 2.3 ], [6, -2.3 ]),   # latus rectum
            ([-6, 2.3 ], [-6, -2.3 ]), # latus rectum
            ([2, 4 ], [2, -4 ]),       # directrix
            ([-2, 4 ], [-2, -4 ]),     # directrix
        ]

        lines = VGroup()
        for start, end in lines_data:
            lines.add(
                Line(
                    start=axes.c2p(start),
                    end=axes.c2p(end),
                    color=colors["grey"]
                )
            )

        points_data = [
            ([0, 0], r"(0, 0)", UP),                      # center
            ([4, 0], r"(a, 0)", DOWN),                    # right vertex
            ([-4, 0], r"(-a, 0)", DOWN),                  # left vertex
            ([6, 0], r"(ae, 0)",UP),                      # right focus
            ([-6, 0], r"(-ae, 0)", UP),                   # left focus
            ([2, 0], r"(\frac{a}{e}, 0)", UP),            # right directrix point
            ([-2, 0], r"(-\frac{a}{e}, 0)", UP),          # left directrix point
            ([6, 2.3], r"(ae, \frac{b^2}{a})", UP),       # latus rectum top right
            ([6, -2.3], r"(ae, -\frac{b^2}{a})", DOWN),   # latus rectum bottom right
            ([-6, 2.3], r"(-ae, \frac{b^2}{a})", UP),     # latus rectum top left
            ([-6, -2.3], r"(-ae, -\frac{b^2}{a})", DOWN), # latus rectum bottom left
        ]

        dots_and_labels = VGroup()
        for point, label, direction in points_data:
            dot = Dot(axes.c2p(point), color=colors["light"])
            label_text = MathTex(label, color=colors["blue"]).next_to(dot, direction)
            dots_and_labels.add(dot, label_text)

        braces = [
            ([0, 0], [4, 0], r"a", DOWN),                  # transverse semi-axis length
            ([0, 0], [0, -2], r"b", RIGHT),                # conjugate semi-axis length
            ([-6, 0], [-6, -2.3], r"\frac{b^2}{a}", LEFT), # semi-latus rectum length
            ([0, -2], [6, -2], r"ae", DOWN),               # focal distance
            ([0, 0], [-2, 0], r"\frac{a}{e}", DOWN)        # distance to directrix
        ]

        braces_and_labels = VGroup()
        for start, end, label, direction in braces:
            brace = BraceBetweenPoints(
                axes.c2p(start),
                axes.c2p(end),
                direction=direction,
                color=colors["grey"]
            )
            label_text = MathTex(label, color=colors["pink"]).next_to(brace, direction)
            braces_and_labels.add(brace, label_text)

        self.add(
            axes,
            hyperbola,
            lines,
            dots_and_labels,
            braces_and_labels,
        )
