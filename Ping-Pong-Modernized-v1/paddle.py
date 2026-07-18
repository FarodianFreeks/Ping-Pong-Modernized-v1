"""Paddle model and movement behaviour."""

from turtle import Turtle

from settings import (
    PADDLE_HEIGHT,
    PADDLE_SPEED,
    PADDLE_WIDTH,
    PLAY_BOTTOM,
    PLAY_TOP,
)


class Paddle(Turtle):
    """A Pong paddle that stays inside the playable court."""

    def __init__(self, x_position: float, color: str) -> None:
        super().__init__(shape="square")
        self.penup()
        self.color(color)
        self.shapesize(
            stretch_wid=PADDLE_HEIGHT / 20,
            stretch_len=PADDLE_WIDTH / 20,
        )
        self.goto(x_position, 0)
        self._start_position = (x_position, 0)

    @property
    def top(self) -> float:
        return self.ycor() + PADDLE_HEIGHT / 2

    @property
    def bottom(self) -> float:
        return self.ycor() - PADDLE_HEIGHT / 2

    @property
    def left(self) -> float:
        return self.xcor() - PADDLE_WIDTH / 2

    @property
    def right(self) -> float:
        return self.xcor() + PADDLE_WIDTH / 2

    def move(self, direction: int) -> None:
        """Move up with 1, down with -1, and clamp to the court."""
        target_y = self.ycor() + PADDLE_SPEED * direction
        highest_y = PLAY_TOP - PADDLE_HEIGHT / 2
        lowest_y = PLAY_BOTTOM + PADDLE_HEIGHT / 2
        clamped_y = max(lowest_y, min(highest_y, target_y))
        self.sety(clamped_y)

    def reset_position(self) -> None:
        self.goto(self._start_position)
