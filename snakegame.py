# ...existing code...
"""
Nokia-style Snake game using tkinter (no pygame required).
Replace pygame with the standard tkinter library so the game runs on systems
without pygame and without building C extensions.
"""

import random
import tkinter as tk
from enum import Enum
from typing import Optional

class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class SnakeGame:
    def __init__(self, width: int = 600, height: int = 600):
        # Game settings
        self.width = width
        self.height = height
        self.grid_size = 20
        self.grid_width = width // self.grid_size
        self.grid_height = height // self.grid_size

        # Colors
        self.BLACK = "#000000"
        self.WHITE = "#FFFFFF"
        self.NOKIA_GREEN = "#9BBC0F"
        self.DARK_GREEN = "#8BAC0F"
        self.LIGHT_GREEN = "#CCFF33"
        self.RED = "#FF0000"
        self.ORANGE = "#FFA500"
        self.GRID_COLOR = "#282828"

        # Tkinter setup
        self.root = tk.Tk()
        self.root.title("Nokia Snake - tkinter")
        self.canvas = tk.Canvas(self.root, width=self.width, height=self.height, bg=self.BLACK, highlightthickness=0)
        self.canvas.pack()

        # Game state
        self.particles = []
        self.reset_game()

        # Bind keys
        self.root.bind("<KeyPress>", self._on_key_press)
        self.root.bind("<KeyRelease-space>", self._on_space_release)
        # Ensure window closes cleanly
        self.root.protocol("WM_DELETE_WINDOW", self.quit)

        # Start loop
        self._running = True
        self._schedule_next_frame()

    def reset_game(self):
        start_x = self.grid_width // 2
        start_y = self.grid_height // 2
        self.snake = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)]
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT

        self.score = 0
        self.game_over = False
        self.speed_boost = False
        self.base_speed = 8    # frames per second
        self.boost_speed = 15  # frames per second

        self.spawn_fruit()
        self.particles.clear()

    def spawn_fruit(self):
        while True:
            x = random.randint(0, self.grid_width - 1)
            y = random.randint(0, self.grid_height - 1)
            if (x, y) not in self.snake:
                self.fruit = (x, y)
                break

    def add_particle_effect(self, x: int, y: int):
        # Create simple particles (no alpha support in tkinter canvases easily)
        for _ in range(8):
            p = {
                "x": x * self.grid_size + self.grid_size // 2,
                "y": y * self.grid_size + self.grid_size // 2,
                "vx": random.uniform(-2.5, 2.5),
                "vy": random.uniform(-2.5, 2.5),
                "life": random.randint(10, 25)
            }
            self.particles.append(p)

    def update_particles(self):
        for p in self.particles[:]:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["life"] -= 1
            if p["life"] <= 0:
                self.particles.remove(p)

    def change_direction(self, new_direction: str):
        if self.game_over:
            return
        direction_map = {
            "UP": Direction.UP,
            "DOWN": Direction.DOWN,
            "LEFT": Direction.LEFT,
            "RIGHT": Direction.RIGHT
        }
        if new_direction in direction_map:
            new_dir = direction_map[new_direction]
            opposite = {
                Direction.UP: Direction.DOWN,
                Direction.DOWN: Direction.UP,
                Direction.LEFT: Direction.RIGHT,
                Direction.RIGHT: Direction.LEFT
            }
            if new_dir != opposite.get(self.direction):
                self.next_direction = new_dir

    def set_speed_boost(self, boost: bool):
        self.speed_boost = boost

    def get_current_speed(self) -> int:
        return self.boost_speed if self.speed_boost else self.base_speed

    def update(self):
        if self.game_over:
            return

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction.value
        new_head = (head_x + dx, head_y + dy)

        # Wall collision
        if (new_head[0] < 0 or new_head[0] >= self.grid_width or
            new_head[1] < 0 or new_head[1] >= self.grid_height):
            self.game_over = True
            return

        # Self collision
        if new_head in self.snake:
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        if new_head == self.fruit:
            self.score += 10
            self.add_particle_effect(new_head[0], new_head[1])
            self.spawn_fruit()
        else:
            self.snake.pop()

        self.update_particles()

    def draw_grid(self):
        # Draw sparse grid lines
        for x in range(0, self.width, self.grid_size):
            self.canvas.create_line(x, 0, x, self.height, fill=self.GRID_COLOR)
        for y in range(0, self.height, self.grid_size):
            self.canvas.create_line(0, y, self.width, y, fill=self.GRID_COLOR)

    def draw_snake_segment(self, x: int, y: int, is_head: bool = False):
        px = x * self.grid_size
        py = y * self.grid_size
        pad = 2
        rect = (px + pad, py + pad, px + self.grid_size - pad, py + self.grid_size - pad)
        color = self.LIGHT_GREEN if is_head else self.NOKIA_GREEN
        self.canvas.create_rectangle(*rect, fill=color, outline=self.DARK_GREEN)
        if is_head:
            # eyes
            eye_r = 2
            ex1 = px + 5; ey = py + 5
            ex2 = px + self.grid_size - 8
            self.canvas.create_oval(ex1, ey, ex1 + eye_r*2, ey + eye_r*2, fill=self.BLACK, outline="")
            self.canvas.create_oval(ex2, ey, ex2 + eye_r*2, ey + eye_r*2, fill=self.BLACK, outline="")

    def draw_fruit(self):
        x, y = self.fruit
        px = x * self.grid_size
        py = y * self.grid_size
        # glow (simple thicker outline)
        self.canvas.create_rectangle(px+1, py+1, px+self.grid_size-1, py+self.grid_size-1, outline=self.ORANGE, width=2)
        # main fruit
        self.canvas.create_rectangle(px+4, py+4, px+self.grid_size-4, py+self.grid_size-4, fill=self.RED, outline="")
        # shine
        self.canvas.create_rectangle(px+6, py+6, px+9, py+9, fill=self.WHITE, outline="")

    def draw_particles(self):
        for p in self.particles:
            size = max(1, int(3 * (p["life"] / 25)))
            x = p["x"]; y = p["y"]
            self.canvas.create_oval(x-size, y-size, x+size, y+size, fill=self.ORANGE, outline="")

    def draw_ui(self):
        # Score
        self.canvas.create_text(60, 12, text=f"Score: {self.score}", fill=self.WHITE, anchor="nw", font=("TkDefaultFont", 12, "bold"))
        # Speed boost
        if self.speed_boost:
            self.canvas.create_text(10, 34, text="SPEED BOOST!", fill=self.LIGHT_GREEN, anchor="nw", font=("TkDefaultFont", 9, "bold"))
        # Game over
        if self.game_over:
            w = self.width; h = self.height
            self.canvas.create_rectangle(0, 0, w, h, fill="#000000", stipple="gray25", outline="")  # semi-transparent effect with stipple
            self.canvas.create_text(w//2, h//2 - 20, text="GAME OVER", fill=self.WHITE, font=("TkDefaultFont", 24, "bold"))
            self.canvas.create_text(w//2, h//2 + 10, text=f"Final Score: {self.score}", fill=self.WHITE, font=("TkDefaultFont", 14))
            self.canvas.create_text(w//2, h//2 + 40, text="Press UP to restart", fill=self.NOKIA_GREEN, font=("TkDefaultFont", 10))

    def draw(self):
        self.canvas.delete("all")
        self.draw_grid()
        if not self.game_over:
            for i, seg in enumerate(self.snake):
                self.draw_snake_segment(seg[0], seg[1], is_head=(i == 0))
            self.draw_fruit()
            self.draw_particles()
        self.draw_ui()

    # Input handling
    def _on_key_press(self, event):
        key = event.keysym
        if key in ("Up", "w"):
            if self.game_over:
                self.handle_restart("UP")
            else:
                self.change_direction("UP")
        elif key in ("Down", "s"):
            self.change_direction("DOWN")
        elif key in ("Left", "a"):
            self.change_direction("LEFT")
        elif key in ("Right", "d"):
            self.change_direction("RIGHT")
        elif key == "space":
            self.set_speed_boost(True)
        elif key == "Escape":
            self.quit()

    def _on_space_release(self, event):
        self.set_speed_boost(False)

    def handle_restart(self, gesture: Optional[str]):
        if self.game_over and gesture == "UP":
            self.reset_game()

    # Main loop scheduling via tkinter .after
    def _schedule_next_frame(self):
        if not self._running:
            return
        # convert frames-per-second to delay ms
        fps = self.get_current_speed()
        delay = max(16, int(1000 / fps))  # cap to avoid super-fast loops
        if not self.game_over:
            self.update()
        self.draw()
        self.root.after(delay, self._schedule_next_frame)

    def quit(self):
        self._running = False
        try:
            self.root.destroy()
        except Exception:
            pass

def run_game():
    game = SnakeGame()
    game.root.mainloop()

if __name__ == "__main__":
    run_game()