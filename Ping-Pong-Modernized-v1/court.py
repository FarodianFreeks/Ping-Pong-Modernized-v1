"""Draw the modern Pong court."""

from turtle import Turtle

from settings import (
    COURT_LINE_COLOR,
    MUTED_TEXT_COLOR,
    PLAY_BOTTOM,
    PLAY_TOP,
    PRIMARY_TEXT_COLOR,
    SCREEN_WIDTH,
)


class Court:
    """Static court lines, title, and player labels."""

    def __init__(self) -> None:
        self.artist = Turtle(visible=False)
        self.artist.speed("fastest")
        self.artist.penup()
        self._draw_border()
        self._draw_center_line()
        self._draw_labels()

    def _draw_border(self) -> None:
        left = -SCREEN_WIDTH / 2 + 20
        right = SCREEN_WIDTH / 2 - 20

        self.artist.color(COURT_LINE_COLOR)
        self.artist.pensize(2)
        self.artist.goto(left, PLAY_TOP)
        self.artist.pendown()
        self.artist.goto(right, PLAY_TOP)
        self.artist.goto(right, PLAY_BOTTOM)
        self.artist.goto(left, PLAY_BOTTOM)
        self.artist.goto(left, PLAY_TOP)
        self.artist.penup()

    def _draw_center_line(self) -> None:
        self.artist.color(COURT_LINE_COLOR)
        self.artist.pensize(3)
        y_position = PLAY_BOTTOM + 10

        while y_position < PLAY_TOP - 10:
            self.artist.goto(0, y_position)
            self.artist.pendown()
            self.artist.goto(0, min(y_position + 14, PLAY_TOP - 10))
            self.artist.penup()
            y_position += 28

    def _draw_labels(self) -> None:
        self.artist.color(PRIMARY_TEXT_COLOR)
        self.artist.goto(0, 266)
        self.artist.write(
            "NEON PONG",
            align="center",
            font=("Arial", 18, "bold"),
        )

        self.artist.color(MUTED_TEXT_COLOR)
        self.artist.goto(-235, 222)
        self.artist.write(
            "PLAYER 1",
            align="center",
            font=("Arial", 10, "bold"),
        )
        self.artist.goto(235, 222)
        self.artist.write(
            "PLAYER 2",
            align="center",
            font=("Arial", 10, "bold"),
        )
