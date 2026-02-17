# Board dimensions
ROWS = 6
COLS = 7

# Cell states
EMPTY = 0
PLAYER_X = 1  # Human (or Player 1)
PLAYER_O = 2  # AI (or Player 2)

# Symbols for display
SYMBOLS = {EMPTY: ".", PLAYER_X: "X", PLAYER_O: "O"}


class ConnectFourGame:
    def __init__(self):
        self.board = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
        self.last_move = None  # (row, col) of the most recent move

    def copy(self):
        new_game = ConnectFourGame()
        new_game.board = [row[:] for row in self.board]
        new_game.last_move = self.last_move
        return new_game

    def get_legal_actions(self):
        center = COLS // 2
        ordered_cols = sorted(range(COLS), key=lambda c: abs(center - c))
        return [c for c in ordered_cols if self.board[0][c] == EMPTY]

    def make_move(self, col, player):
        for row in range(ROWS - 1, -1, -1):
            if self.board[row][col] == EMPTY:
                self.board[row][col] = player
                self.last_move = (row, col)
                return row
        return -1 

    def undo_move(self, col):
        for row in range(ROWS):
            if self.board[row][col] != EMPTY:
                self.board[row][col] = EMPTY
                break

    def check_winner(self):
        for row in range(ROWS):
            for col in range(COLS):
                if self.board[row][col] == EMPTY:
                    continue
                player = self.board[row][col]

                # Horizontal →
                if col + 3 < COLS:
                    if all(self.board[row][col + i] == player for i in range(4)):
                        return player

                # Vertical ↓
                if row + 3 < ROWS:
                    if all(self.board[row + i][col] == player for i in range(4)):
                        return player

                # Diagonal ↘
                if row + 3 < ROWS and col + 3 < COLS:
                    if all(self.board[row + i][col + i] == player for i in range(4)):
                        return player

                # Diagonal ↗
                if row - 3 >= 0 and col + 3 < COLS:
                    if all(self.board[row - i][col + i] == player for i in range(4)):
                        return player

        return None

    def is_board_full(self):
        return all(self.board[0][col] != EMPTY for col in range(COLS))

    def is_terminal(self):
        return self.check_winner() is not None or self.is_board_full()

    def utility(self, player):
        winner = self.check_winner()
        if winner == player:
            return 1
        elif winner is not None:
            return -1
        return 0  # Draw

    def display_board(self):
        print()
        header = "  " + "   ".join(str(i + 1) for i in range(COLS))
        print(header)
        print("  " + "---" * COLS + "-")

        for row in range(ROWS):
            row_str = "| " + " | ".join(SYMBOLS[self.board[row][col]] for col in range(COLS)) + " |"
            print(row_str)

        print("  " + "---" * COLS + "-")
        print()

    def __str__(self):
        #Return a string representation of the board.
        lines = []
        for row in range(ROWS):
            lines.append(" ".join(SYMBOLS[self.board[row][col]] for col in range(COLS)))
        return "\n".join(lines)
