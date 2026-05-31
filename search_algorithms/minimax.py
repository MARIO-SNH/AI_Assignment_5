from game import TicTacToe


def minimax(game, is_maximizing):
    if game.is_terminal():
        return game.evaluate()

    if is_maximizing:
        best_score = float("-inf")

        for row, col in game.available_moves():
            game.make_move(row, col, "X")
            score = minimax(game, False)
            game.undo_move(row, col)
            best_score = max(best_score, score)

        return best_score

    else:
        best_score = float("inf")

        for row, col in game.available_moves():
            game.make_move(row, col, "O")
            score = minimax(game, True)
            game.undo_move(row, col)
            best_score = min(best_score, score)

        return best_score


def best_move_minimax(game):
    best_score = float("-inf")
    move = None

    for row, col in game.available_moves():
        game.make_move(row, col, "X")
        score = minimax(game, False)
        game.undo_move(row, col)

        if score > best_score:
            best_score = score
            move = (row, col)

    return move


if __name__ == "__main__":
    game = TicTacToe([
        ["X", "X", " "],
        ["O", "O", " "],
        [" ", " ", " "]
    ])

    print("Current board:")
    game.print_board()

    move = best_move_minimax(game)
    print("Best move using Minimax:", move)