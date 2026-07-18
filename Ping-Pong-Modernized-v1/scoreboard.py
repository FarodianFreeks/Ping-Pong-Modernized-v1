"""Score and game-state messages."""

from turtle import Turtle

from settings import (
    ACCENT_COLOR,
    LEFT_PLAYER_COLOR,
    MUTED_TEXT_COLOR,
    PRIMARY_TEXT_COLOR,
    RIGHT_PLAYER_COLOR,
)


class Scoreboard:
    """Draw scores, instructions, and status messages."""

    def __init__(self) -> None:
        self.left_score = 0
        self.right_score = 0

        self.score_writer = self._make_writer()
        self.message_writer = self._make_writer()
        self.controls_writer = self._make_writer()

        self._draw_scores()
        self._draw_controls()

    @staticmethod
    def _make_writer() -> Turtle:
        writer = Turtle(visible=False)
        writer.penup()
        return writer

    def _draw_scores(self) -> None:
        self.score_writer.clear()

        self.score_writer.color(LEFT_PLAYER_COLOR)
        self.score_writer.goto(-120, 165)
        self.score_writer.write(
            str(self.left_score),
            align="center",
            font=("Arial", 54, "bold"),
        )

        self.score_writer.color(RIGHT_PLAYER_COLOR)
        self.score_writer.goto(120, 165)
        self.score_writer.write(
            str(self.right_score),
            align="center",
            font=("Arial", 54, "bold"),
        )

    def _draw_controls(self) -> None:
        self.controls_writer.color(MUTED_TEXT_COLOR)
        self.controls_writer.goto(0, -286)
        self.controls_writer.write(
            "W / S     •     ↑ / ↓     •     P pause     •     R restart",
            align="center",
            font=("Arial", 10, "normal"),
        )

    def point_for_left(self) -> None:
        self.left_score += 1
        self._draw_scores()

    def point_for_right(self) -> None:
        self.right_score += 1
        self._draw_scores()

    def reset(self) -> None:
        self.left_score = 0
        self.right_score = 0
        self._draw_scores()

    def show_start_message(self) -> None:
        self._show_message(
            "PRESS SPACE TO PLAY",
            "First player to 7 wins",
        )

    def show_pause_message(self) -> None:
        self._show_message("PAUSED", "Press P to continue")

    def show_point_message(self, player_name: str) -> None:
        self._show_message(f"POINT — {player_name}", "Next serve starting...")

    def show_winner(self, player_name: str) -> None:
        self._show_message(
            f"{player_name} WINS",
            "Press R for a new match",
        )

    def clear_message(self) -> None:
        self.message_writer.clear()

    def _show_message(self, heading: str, subtitle: str) -> None:
        self.message_writer.clear()
        self.message_writer.color(PRIMARY_TEXT_COLOR)
        self.message_writer.goto(0, 20)
        self.message_writer.write(
            heading,
            align="center",
            font=("Arial", 22, "bold"),
        )

        self.message_writer.color(ACCENT_COLOR)
        self.message_writer.goto(0, -16)
        self.message_writer.write(
            subtitle,
            align="center",
            font=("Arial", 11, "normal"),
        )
