# 🐍 Snake Game (tkinter) README

## 🎮 Nokia-Style Snake Game

A faithful recreation of the classic Snake game, built entirely with Python's standard tkinter library. This project showcases how to build a smooth, event-driven game without relying on external libraries like Pygame, making it highly portable and easy to run.

## ✨ Features

*   Pure Python/tkinter: No external dependencies, ensuring compatibility across all standard Python environments.
*   Classic Gameplay: Includes core mechanics like wall and self-collision detection.
*   Direction Buffering: Queues the next direction to prevent immediate 180-degree turns and improve responsiveness.
*   Speed Boost: Hold down the Spacebar to temporarily increase the snake's speed.
*   Grid System: The game operates on a defined grid for precise movement.
*   Game Over Screen: Displays the final score and an option to restart.
*   Simple Visual Effects: Includes a subtle, pulsing particle effect upon eating fruit.
*   "Nokia" Aesthetics: Uses a color palette inspired by the classic green-screen handheld game.

## 💻 Installation and Setup

Since the game uses only the standard Python library (tkinter is included with most Python installations), no extra installation steps are required!

### Prerequisites

*   Python 3.x

### How to Run

*   Save the provided code into a file named snake_game.py.
*   Open your terminal or command prompt.
*   Navigate to the directory where you saved the file.
*   Run the game using the Python interpreter:

   python
   python snake_game.py
   

## 🕹 Controls

| Action        | Key(s)                     | Notes                                      |
|---------------|----------------------------|--------------------------------------------|
| Move Up       | \uparrow / W             | Change snake direction to Up.              |
| Move Down     | \downarrow / S           | Change snake direction to Down.            |
| Move Left     | \leftarrow / A            | Change snake direction to Left.            |
| Move Right    | \rightarrow / D           | Change snake direction to Right.           |
| Speed Boost   | Spacebar (Hold)            | Temporarily increases the snake's speed.   |
| Restart Game  | \uparrow (on game over screen) | Start a new game.                          |
| Quit Game     | Esc                        | Close the application window.             |

## 🛠 Code Structure Overview

The game logic is encapsulated within the SnakeGame class.

*   Direction (Enum): Defines the possible movement vectors.
*   __init__: Sets up the game window, canvas, and binds user input.
*   reset_game: Initializes or resets the snake's position, direction, score, and speed.
*   update: The core logic function, handling movement, collision checks, and score updates.
*   draw: Handles all visual rendering, including the grid, snake, fruit, particles, and UI elements.
*   _schedule_next_frame: Uses self.root.after() to create the main game loop, providing smooth, time-based updates independent of the OS clock.

## 📝 Future Improvements

*   Adding different fruit/power-up types.
*   Implementing a high-score saving feature.
*   Creating an option for "Teleport" mode (wrapping around the screen).
