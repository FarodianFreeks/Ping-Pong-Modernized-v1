"""Run the modernised two-player Ping Pong game."""

import random
import time
import turtle
from turtle import Screen

from ball import Ball
from court import Court
from paddle import Paddle
from scoreboard import Scoreboard
from settings import (
    BACKGROUND_COLOR,
    BALL_RADIUS,
    FRAME_DELAY_MS,
    GOAL_X,
    LEFT_PLAYER_COLOR,
    PADDLE_X,
    PLAY_BOTTOM,
    PLAY_TOP,
    RIGHT_PLAYER_COLOR,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    SERVE_DELAY_SECONDS,
    WINNING_SCORE,
)


class PongGame:
    """Own the game state, input handling, collisions, and frame loop."""

    def __init__(self) -> None:
        self.screen = Screen()
        self.screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
        self.screen.bgcolor(BACKGROUND_COLOR)
        self.screen.title("Neon Pong")
        self.screen.tracer(0)

        self.court = Court()
        self.left_paddle = Paddle(-PADDLE_X, LEFT_PLAYER_COLOR)
        self.right_paddle = Paddle(PADDLE_X, RIGHT_PLAYER_COLOR)
        self.ball = Ball()
        self.scoreboard = Scoreboard()

        self.keys_pressed: set[str] = set()
        self.state = "ready"
        self.state_before_pause = "playing"
        self.next_serve_direction = random.choice((-1, 1))
        self.serve_time = 0.0

        self._bind_controls()
        self.scoreboard.show_start_message()
        self.screen.update()

    def _bind_controls(self) -> None:
        self.screen.listen()

        self._bind_held_key("w")
        self._bind_held_key("s")
        self._bind_held_key("Up")
        self._bind_held_key("Down")

        self.screen.onkey(self.start_game, "space")
        self.screen.onkey(self.toggle_pause, "p")
        self.screen.onkey(self.toggle_pause, "P")
        self.screen.onkey(self.restart_match, "r")
        self.screen.onkey(self.restart_match, "R")
        self.screen.onkey(self.screen.bye, "Escape")

        window = self.screen.getcanvas().winfo_toplevel()
        window.bind("<FocusOut>", lambda _event: self.keys_pressed.clear())

    def _bind_held_key(self, key: str) -> None:
        self.screen.onkeypress(
            lambda pressed_key=key: self.keys_pressed.add(pressed_key),
            key,
        )
        self.screen.onkeyrelease(
            lambda released_key=key: self.keys_pressed.discard(released_key),
            key,
        )

    def start_game(self) -> None:
        if self.state != "ready":
            return

        self.scoreboard.clear_message()
        self.ball.serve(self.next_serve_direction)
        self.state = "playing"

    def toggle_pause(self) -> None:
        if self.state in {"ready", "game_over"}:
            return

        if self.state == "paused":
            self.state = self.state_before_pause
            if self.state == "serving":
                self.serve_time = time.monotonic() + SERVE_DELAY_SECONDS
            self.scoreboard.clear_message()
            return

        self.state_before_pause = self.state
        self.state = "paused"
        self.scoreboard.show_pause_message()

    def restart_match(self) -> None:
        self.keys_pressed.clear()
        self.left_paddle.reset_position()
        self.right_paddle.reset_position()
        self.ball.stop_at_center()
        self.scoreboard.reset()
        self.scoreboard.show_start_message()
        self.next_serve_direction = random.choice((-1, 1))
        self.state = "ready"

    def _move_paddles(self) -> None:
        if "w" in self.keys_pressed:
            self.left_paddle.move(1)
        if "s" in self.keys_pressed:
            self.left_paddle.move(-1)
        if "Up" in self.keys_pressed:
            self.right_paddle.move(1)
        if "Down" in self.keys_pressed:
            self.right_paddle.move(-1)

    def _handle_wall_collision(self) -> None:
        if self.ball.top >= PLAY_TOP and self.ball.velocity_y > 0:
            self.ball.sety(PLAY_TOP - BALL_RADIUS)
            self.ball.bounce_vertical()
        elif self.ball.bottom <= PLAY_BOTTOM and self.ball.velocity_y < 0:
            self.ball.sety(PLAY_BOTTOM + BALL_RADIUS)
            self.ball.bounce_vertical()

    @staticmethod
    def _vertical_overlap(ball: Ball, paddle: Paddle) -> bool:
        return ball.top >= paddle.bottom and ball.bottom <= paddle.top

    def _handle_paddle_collisions(self) -> None:
        if (
            self.ball.velocity_x > 0
            and self.ball.right >= self.right_paddle.left
            and self.ball.xcor() < self.right_paddle.xcor()
            and self._vertical_overlap(self.ball, self.right_paddle)
        ):
            self.ball.setx(self.right_paddle.left - BALL_RADIUS)
            self.ball.bounce_from_paddle(self.right_paddle.ycor(), -1)

        elif (
            self.ball.velocity_x < 0
            and self.ball.left <= self.left_paddle.right
            and self.ball.xcor() > self.left_paddle.xcor()
            and self._vertical_overlap(self.ball, self.left_paddle)
        ):
            self.ball.setx(self.left_paddle.right + BALL_RADIUS)
            self.ball.bounce_from_paddle(self.left_paddle.ycor(), 1)

    def _handle_scoring(self) -> None:
        if self.ball.left > GOAL_X:
            self.scoreboard.point_for_left()
            self._after_point("PLAYER 1", 1)
        elif self.ball.right < -GOAL_X:
            self.scoreboard.point_for_right()
            self._after_point("PLAYER 2", -1)

    def _after_point(self, player_name: str, next_direction: int) -> None:
        self.ball.stop_at_center()

        if (
            self.scoreboard.left_score >= WINNING_SCORE
            or self.scoreboard.right_score >= WINNING_SCORE
        ):
            self.state = "game_over"
            self.scoreboard.show_winner(player_name)
            return

        self.next_serve_direction = next_direction
        self.serve_time = time.monotonic() + SERVE_DELAY_SECONDS
        self.state = "serving"
        self.scoreboard.show_point_message(player_name)

    def _update_serve(self) -> None:
        if time.monotonic() < self.serve_time:
            return

        self.scoreboard.clear_message()
        self.ball.serve(self.next_serve_direction)
        self.state = "playing"

    def game_loop(self) -> None:
        try:
            if self.state in {"playing", "serving"}:
                self._move_paddles()

            if self.state == "playing":
                self.ball.move()
                self._handle_wall_collision()
                self._handle_paddle_collisions()
                self._handle_scoring()
            elif self.state == "serving":
                self._update_serve()

            self.screen.update()
            self.screen.ontimer(self.game_loop, FRAME_DELAY_MS)
        except turtle.Terminator:
            # The window was closed while a timer callback was pending.
            return

    def run(self) -> None:
        self.game_loop()
        self.screen.mainloop()


if __name__ == "__main__":
    PongGame().run()
