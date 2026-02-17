
import math
from game import (
    ConnectFourGame, ROWS, COLS, EMPTY, PLAYER_X, PLAYER_O
)

# Global counter for nodes expanded (reset per move decision)
nodes_expanded = 0


def reset_counter():
    global nodes_expanded
    nodes_expanded = 0


def get_nodes_expanded():
    return nodes_expanded


# Heuristic Evaluation (for depth-limited search)
def _evaluate_window(window, player):
    """
    Score a window of 4 cells from the perspective of `player`.

    Scoring heuristic:
        4 in a row  → +100  (winning)
        3 + 1 empty → +5    (strong threat)
        2 + 2 empty → +2    (developing)
        Opponent 3 + 1 empty → -4  (urgent block needed)

    Args:
        window: List of 4 cell values.
        player: The player to evaluate for.

    Returns:
        Integer score for this window.
    """
    opponent = PLAYER_O if player == PLAYER_X else PLAYER_X
    score = 0

    if window.count(player) == 4:
        score += 100
    elif window.count(player) == 3 and window.count(EMPTY) == 1:
        score += 5
    elif window.count(player) == 2 and window.count(EMPTY) == 2:
        score += 2

    if window.count(opponent) == 3 and window.count(EMPTY) == 1:
        score -= 4

    return score


def heuristic_eval(game, player):
    """
    Evaluate the board heuristically for `player` when the search depth
    limit is reached (non-terminal state).

    The evaluation considers:
      1. Center column preference (pieces in the center are more versatile)
      2. All horizontal, vertical, and diagonal windows of 4

    Args:
        game: A ConnectFourGame instance.
        player: The player to evaluate for.

    Returns:
        A floating-point heuristic score (higher is better for `player`).
    """
    board = game.board
    score = 0

    # Favor center column
    center_col = COLS // 2
    center_array = [board[row][center_col] for row in range(ROWS)]
    score += center_array.count(player) * 3

    # Horizontal windows
    for row in range(ROWS):
        for col in range(COLS - 3):
            window = [board[row][col + i] for i in range(4)]
            score += _evaluate_window(window, player)

    # Vertical windows
    for col in range(COLS):
        for row in range(ROWS - 3):
            window = [board[row + i][col] for i in range(4)]
            score += _evaluate_window(window, player)

    # Diagonal ↘ windows
    for row in range(ROWS - 3):
        for col in range(COLS - 3):
            window = [board[row + i][col + i] for i in range(4)]
            score += _evaluate_window(window, player)

    # Diagonal ↗ windows
    for row in range(3, ROWS):
        for col in range(COLS - 3):
            window = [board[row - i][col + i] for i in range(4)]
            score += _evaluate_window(window, player)

    return score



def minimax(game, depth, is_maximizing, player, alpha=-math.inf, beta=math.inf):
    """
    Returns:
        The minimax utility value of the current game state.
    """
    global nodes_expanded
    nodes_expanded += 1

    opponent = PLAYER_O if player == PLAYER_X else PLAYER_X

    if game.is_terminal():
        winner = game.check_winner()
        if winner == player:
            return 1000 + depth  
        elif winner == opponent:
            return -1000 - depth 
        else:
            return 0  

    if depth == 0:
        return heuristic_eval(game, player)

    legal_actions = game.get_legal_actions()

    if is_maximizing:
        max_eval = -math.inf
        for col in legal_actions:
            game.make_move(col, player)
            eval_score = minimax(game, depth - 1, False, player, alpha, beta)
            game.undo_move(col)

            max_eval = max(max_eval, eval_score)
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break 
        return max_eval
    else:
        min_eval = math.inf
        for col in legal_actions:
            game.make_move(col, opponent)
            eval_score = minimax(game, depth - 1, True, player, alpha, beta)
            game.undo_move(col)

            min_eval = min(min_eval, eval_score)
            beta = min(beta, eval_score)
            if beta <= alpha:
                break 
        return min_eval


# Best Move Selection
def get_best_move(game, player, max_depth=6):
    """
    Returns:
        A tuple (best_col, nodes_expanded) where `best_col` is the
        optimal column index and `nodes_expanded` is the number of
        game-tree nodes evaluated during the search.
    """
    reset_counter()

    best_col = None
    best_score = -math.inf

    for col in game.get_legal_actions():
        game.make_move(col, player)
        score = minimax(game, max_depth - 1, False, player)
        game.undo_move(col)

        if score > best_score:
            best_score = score
            best_col = col

    return best_col, get_nodes_expanded()
