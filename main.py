import sys
import time
from game import ConnectFourGame, PLAYER_X, PLAYER_O, COLS, SYMBOLS
from minimax import get_best_move

DIFFICULTY = {
    "1": ("Easy",   2),
    "2": ("Medium", 4),
    "3": ("Hard",   6),
}


def print_banner():
    """Display the welcome banner."""
    print("=" * 50)
    print("      CONNECT FOUR — MINIMAX AI AGENT")
    print("=" * 50)
    print()
    print("  Connect four pieces in a row (horizontal,")
    print("  vertical, or diagonal) to win!")
    print()
    print("  The AI uses the Minimax algorithm with")
    print("  Alpha-Beta pruning to select optimal moves.")
    print()


def choose_difficulty():
    """Prompt the user to select a difficulty level."""
    print("Select difficulty:")
    print("  1) Easy   (depth 2)")
    print("  2) Medium (depth 4)")
    print("  3) Hard   (depth 6)")
    print()

    while True:
        choice = input("Enter choice [1/2/3]: ").strip()
        if choice in DIFFICULTY:
            name, depth = DIFFICULTY[choice]
            print(f"\n  → Difficulty: {name} (search depth = {depth})\n")
            return depth
        print("  Invalid choice. Please enter 1, 2, or 3.")


def choose_starting_player():
    """Let the user decide who goes first."""
    print("Who should go first?")
    print("  1) Human  (you play as X)")
    print("  2) AI     (AI plays as X)")
    print()

    while True:
        choice = input("Enter choice [1/2]: ").strip()
        if choice == "1":
            print("\n  → You go first (X). AI plays as O.\n")
            return PLAYER_X, PLAYER_O  # human, ai
        elif choice == "2":
            print("\n  → AI goes first (X). You play as O.\n")
            return PLAYER_O, PLAYER_X  # human, ai
        print("  Invalid choice. Please enter 1 or 2.")


def get_human_move(game):
    """
    Prompt the human player for a valid column number.

    Repeats until a legal column (1–7) with available space is entered.
    """
    legal = game.get_legal_actions()

    while True:
        try:
            raw = input(f"Your move (column 1-{COLS}): ").strip()
            if raw.lower() in ("q", "quit", "exit"):
                print("\nThanks for playing! Goodbye.\n")
                sys.exit(0)

            col = int(raw) - 1  # Convert to 0-indexed
            if col < 0 or col >= COLS:
                print(f"  Column must be between 1 and {COLS}.")
                continue
            if col not in legal:
                print("  That column is full. Choose another.")
                continue
            return col

        except ValueError:
            print("  Please enter a valid number.")


def play_game():
    print_banner()
    max_depth = choose_difficulty()
    human_player, ai_player = choose_starting_player()

    game = ConnectFourGame()
    current_player = PLAYER_X  # X always moves first
    total_nodes = 0
    move_count = 0

    game.display_board()

    while not game.is_terminal():
        if current_player == human_player:
            # --- Human Turn ---
            col = get_human_move(game)
            game.make_move(col, human_player)
            move_count += 1
            print(f"\n  You placed {SYMBOLS[human_player]} in column {col + 1}.")

        else:
            # --- AI Turn ---
            print("  AI is thinking...")
            start_time = time.time()
            col, nodes = get_best_move(game, ai_player, max_depth)
            elapsed = time.time() - start_time
            game.make_move(col, ai_player)
            move_count += 1
            total_nodes += nodes

            print(f"\n  AI placed {SYMBOLS[ai_player]} in column {col + 1}.")
            print(f"  (Nodes expanded: {nodes:,} | Time: {elapsed:.2f}s)")

        game.display_board()

        # Switch turn
        current_player = PLAYER_O if current_player == PLAYER_X else PLAYER_X

    # --- Game Over ---
    print("=" * 50)
    winner = game.check_winner()
    if winner == human_player:
        print("  🎉 Congratulations! You won!")
    elif winner == ai_player:
        print("  🤖 The AI wins! Better luck next time.")
    else:
        print("  🤝 It's a draw!")

    print(f"\n  Total moves played : {move_count}")
    print(f"  Total AI nodes expanded: {total_nodes:,}")
    print("=" * 50)
    print()


def main():
    while True:
        play_game()
        again = input("Play again? [y/n]: ").strip().lower()
        if again not in ("y", "yes"):
            print("\nThanks for playing! Goodbye.\n")
            break


if __name__ == "__main__":
    main()
