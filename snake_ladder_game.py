"""Simple Snake and Ladder visual game using tkinter.

Run:
    python snake_ladder_game.py
"""

from __future__ import annotations

import random
import tkinter as tk
from dataclasses import dataclass

BOARD_SIZE = 10
TOTAL_CELLS = BOARD_SIZE * BOARD_SIZE
CELL_SIZE = 60
PADDING = 20

# cell -> destination mapping
SNAKES_AND_LADDERS: dict[int, int] = {
    3: 22,
    5: 8,
    11: 26,
    20: 29,
    27: 1,
    21: 9,
    17: 4,
    19: 7,
    32: 50,
    34: 12,
    47: 16,
    39: 60,
    49: 33,
    62: 18,
    64: 42,
    70: 92,
    73: 53,
    87: 24,
    95: 75,
    99: 78,
}


@dataclass
class Player:
    name: str
    position: int = 1


class SnakeLadderGame:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Snake and Ladder")

        canvas_size = BOARD_SIZE * CELL_SIZE + (2 * PADDING)
        self.canvas = tk.Canvas(root, width=canvas_size, height=canvas_size, bg="white")
        self.canvas.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

        self.player = Player("You")

        self.status_var = tk.StringVar(value="Welcome! Click Roll Dice to start.")
        self.status_label = tk.Label(root, textvariable=self.status_var, anchor="w")
        self.status_label.grid(row=1, column=0, sticky="ew", padx=10)

        self.roll_button = tk.Button(root, text="Roll Dice", command=self.take_turn)
        self.roll_button.grid(row=1, column=1, padx=10, pady=5, sticky="e")

        self.draw_board()
        self.draw_player()

    def cell_to_xy(self, cell: int) -> tuple[int, int]:
        row_from_bottom = (cell - 1) // BOARD_SIZE
        col_in_row = (cell - 1) % BOARD_SIZE

        # zig-zag pattern: even rows left->right, odd rows right->left
        if row_from_bottom % 2 == 0:
            col = col_in_row
        else:
            col = BOARD_SIZE - 1 - col_in_row

        x = PADDING + col * CELL_SIZE
        y = PADDING + (BOARD_SIZE - 1 - row_from_bottom) * CELL_SIZE
        return x, y

    def draw_board(self) -> None:
        for cell in range(1, TOTAL_CELLS + 1):
            x, y = self.cell_to_xy(cell)
            color = "#f7f7f7" if cell % 2 else "#dfefff"
            self.canvas.create_rectangle(x, y, x + CELL_SIZE, y + CELL_SIZE, fill=color, outline="black")
            self.canvas.create_text(x + 12, y + 10, text=str(cell), font=("Arial", 8), fill="#444")

        # Draw snakes/ladders as lines
        for start, end in SNAKES_AND_LADDERS.items():
            sx, sy = self.cell_to_xy(start)
            ex, ey = self.cell_to_xy(end)
            line_color = "#2e8b57" if end > start else "#b22222"
            self.canvas.create_line(
                sx + CELL_SIZE // 2,
                sy + CELL_SIZE // 2,
                ex + CELL_SIZE // 2,
                ey + CELL_SIZE // 2,
                fill=line_color,
                width=4,
                arrow=tk.LAST,
            )

    def draw_player(self) -> None:
        self.canvas.delete("player")
        x, y = self.cell_to_xy(self.player.position)
        margin = 14
        self.canvas.create_oval(
            x + margin,
            y + margin,
            x + CELL_SIZE - margin,
            y + CELL_SIZE - margin,
            fill="#ff9800",
            outline="#e65100",
            width=2,
            tags="player",
        )

    def take_turn(self) -> None:
        roll = random.randint(1, 6)
        old_pos = self.player.position
        next_pos = old_pos + roll

        if next_pos > TOTAL_CELLS:
            self.status_var.set(f"You rolled {roll}. Need exact number to finish!")
            return

        self.player.position = next_pos
        message = f"You rolled {roll}. Moved to {self.player.position}."

        if self.player.position in SNAKES_AND_LADDERS:
            destination = SNAKES_AND_LADDERS[self.player.position]
            if destination > self.player.position:
                message += f" Ladder! Climb up to {destination}."
            else:
                message += f" Snake! Slide down to {destination}."
            self.player.position = destination

        self.draw_player()

        if self.player.position == TOTAL_CELLS:
            self.status_var.set(message + " You win! 🎉")
            self.roll_button.config(state=tk.DISABLED)
        else:
            self.status_var.set(message)


def main() -> None:
    root = tk.Tk()
    SnakeLadderGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
