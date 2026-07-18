"""Ball physics for the Ping Pong game."""

import math
import random
from turtle import Turtle

from settings import (
    BALL_COLOR,
    BALL_MAX_SPEED,
    BALL_RADIUS,
    BALL_SPEED_INCREASE,
    BALL_START_SPEED,
    MAX_BOUNCE_ANGLE,
    PADDLE_HEIGHT,
)


class Ball(Turtle):
    """A ball with predictable, frame-based Pong physics."""

    def __init__(self) -> None:
        super().__init__(shape="circle")
        self.penup()
        self.color(BALL_COLOR)
        self.shapesize(stretch_wid=BALL_RADIUS / 10, stretch_len=BALL_RADIUS / 10)
        self.velocity_x = 0.0
        self.velocity_y = 0.0
        self.current_speed = BALL_START_SPEED

    @property
    def left(self) -> float:
        return self.xcor() - BALL_RADIUS

    @property
    def right(self) -> float:
        return self.xcor() + BALL_RADIUS

    @property
    def top(self) -> float:
        return self.ycor() + BALL_RADIUS

    @property
    def bottom(self) -> float:
        return self.ycor() - BALL_RADIUS

    def move(self) -> None:
        self.goto(
            self.xcor() + self.velocity_x,
            self.ycor() + self.velocity_y,
        )

    def serve(self, horizontal_direction: int) -> None:
        """Serve left (-1) or right (1) at a varied but fair angle."""
        self.goto(0, 0)
        self.current_speed = BALL_START_SPEED
        angle_degrees = random.choice((-35, -27, 27, 35))
        angle_radians = math.radians(angle_degrees)
        self.velocity_x = (
            horizontal_direction * self.current_speed * math.cos(angle_radians)
        )
        self.velocity_y = self.current_speed * math.sin(angle_radians)
        self.showturtle()

    def stop_at_center(self) -> None:
        self.goto(0, 0)
        self.velocity_x = 0.0
        self.velocity_y = 0.0

    def bounce_vertical(self) -> None:
        self.velocity_y *= -1

    def bounce_from_paddle(self, paddle_y: float, horizontal_direction: int) -> None:
        """Change the angle based on where the ball hits the paddle."""
        relative_hit = (self.ycor() - paddle_y) / (PADDLE_HEIGHT / 2)
        relative_hit = max(-1.0, min(1.0, relative_hit))

        self.current_speed = min(
            BALL_MAX_SPEED,
            self.current_speed + BALL_SPEED_INCREASE,
        )

        bounce_angle = math.radians(relative_hit * MAX_BOUNCE_ANGLE)
        self.velocity_x = (
            horizontal_direction * self.current_speed * math.cos(bounce_angle)
        )
        self.velocity_y = self.current_speed * math.sin(bounce_angle)
