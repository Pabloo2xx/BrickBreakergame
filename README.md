# Brick Breaker Game

This workspace contains two versions of a simple Brick Breaker game:

- `game.py` — a Python + pygame implementation (playable with keyboard).
- `BrickBreaker.java` & `MapGenerator.java` — a Java Swing implementation.

This README explains how to run each, controls, and common troubleshooting steps.

---

## Running the Python (pygame) version

Requirements:

- Python 3.10+ (this project was tested with Python 3.12)
- pygame (install via pip)

Recommended steps (PowerShell):

1. From the project root (where `game.py` lives):

```powershell
# Optional: create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install pygame
python -m pip install --upgrade pip
python -m pip install pygame

# Run the game
python .\game.py
```

Notes:

- Use the full Python executable path if `python` points to a different interpreter, for example:
  `C:/Users/pablo/AppData/Local/Programs/Python/Python312/python.exe -m pip install pygame`
- The game window opens; use left/right arrow keys to move the paddle.
- When you lose or win, the window stays open and shows a message. Press Enter to restart or Esc to quit.

## Running the Java (Swing) version

Requirements:

- Java JDK (javac and java on your PATH)

Compile and run (PowerShell):

```powershell
# From the project root where .java files are located
javac BrickBreaker.java MapGenerator.java
java BrickBreaker
```

Notes:

- If you get compilation errors, ensure you have a JDK (not just a JRE) and that `javac` is available on PATH.
- If the Java files are placed in a package, compile/run with correct package-qualified names and folder structure.

## Controls (both versions)

- Left arrow: move paddle left
- Right arrow: move paddle right
- Enter: restart after win/lose
- Esc: quit (in the Python version)

## Troubleshooting

- "Import 'pygame' could not be resolved": make sure VS Code (or your editor) is set to the same Python interpreter where you installed pygame.
- If the game window opens then closes immediately when run from the terminal: run it from a terminal (not double-click), and watch for printed messages. The Python version now keeps the window open on game over and waits for Enter to restart.

## Contributing

- If you want features (sound, levels, lives, better scoring), open an issue or ask me to implement it.

## License

- This small project has no license file. Add one if you plan to distribute it.
