# Connect Four — Minimax Game-Playing Agent

A Python implementation of a **Connect Four** game-playing agent that uses the **Minimax algorithm** with **Alpha-Beta pruning** to make optimal decisions against a human player.

## Features

- **Connect Four** — a classic 6×7 two-player strategy game
- **Minimax Algorithm** — recursive adversarial search for optimal play
- **Alpha-Beta Pruning** — efficient game-tree exploration by cutting irrelevant branches
- **Depth-Limited Search** — configurable search depth with heuristic evaluation
- **Heuristic Evaluation Function** — scores non-terminal states based on piece positions, threats, and center control
- **Difficulty Levels** — Easy (depth 2), Medium (depth 4), Hard (depth 6)
- **Starting Player Selection** — choose whether human or AI moves first
- **Performance Metrics** — tracks nodes expanded and search time per move

## Project Structure

```
min-max-agent/
├── game.py        # Game engine: board, moves, terminal detection, utility
├── minimax.py     # Minimax algorithm with alpha-beta pruning & heuristics
├── main.py        # CLI interface and game loop
├── report.tex     # LaTeX report (2–3 pages)
└── README.md      # This file
```

## Requirements

- **Python 3.7+** (no external dependencies)
- **LaTeX distribution** (optional, for compiling the report — e.g., TeX Live, MiKTeX)

## How to Run

### 1. Play the Game

```bash
python3 main.py
```

Follow the on-screen prompts to:
1. Select a difficulty level (Easy / Medium / Hard)
2. Choose the starting player (Human or AI)
3. Enter column numbers (1–7) to drop your pieces
4. Type `q` to quit at any time

### 2. Compile the Report (Optional)

```bash
pdflatex report.tex
```

## Game Rules

1. Two players take turns dropping pieces into a 7-column, 6-row grid.
2. Pieces fall to the lowest available position in the chosen column.
3. The first player to connect **four** pieces in a row — horizontally, vertically, or diagonally — wins.
4. If all 42 cells are filled with no winner, the game is a **draw**.

## How the AI Works

The AI agent uses the **Minimax algorithm** to search the game tree:

- **Maximizing player** (AI) picks moves that maximize the evaluation score.
- **Minimizing player** (opponent) picks moves that minimize the score.
- **Alpha-Beta pruning** skips branches that cannot influence the final decision.
- When the **depth limit** is reached, a **heuristic function** estimates the board value based on:
  - Center-column control
  - Partial streaks (2-in-a-row, 3-in-a-row)
  - Opponent threat blocking

## Course Information

- **Course**: Artificial Intelligence
- **Program**: Master of Science in Artificial Intelligence
- **University**: Addis Ababa University
- **Instructor**: Dr. Natnael Argaw Wondimu

## License

This project was developed as an academic assignment and is intended for educational purposes.
