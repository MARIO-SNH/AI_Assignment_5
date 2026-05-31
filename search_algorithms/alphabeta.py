from game import TicTacToe


def alpha_beta(game, alpha, beta, is_maximizing):
    if game.is_terminal():
        return game.evaluate()

    if is_maximizing:
        best_score = float("-inf")

        for row, col in game.available_moves():
            game.make_move(row, col, "X")
            score = alpha_beta(game, alpha, beta, False)
            game.undo_move(row, col)

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            if beta <= alpha:
                break

        return best_score

    else:
        best_score = float("inf")

        for row, col in game.available_moves():
            game.make_move(row, col, "O")
            score = alpha_beta(game, alpha, beta, True)
            game.undo_move(row, col)

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score


def best_move_alpha_beta(game):
    best_score = float("-inf")
    move = None

    for row, col in game.available_moves():
        game.make_move(row, col, "X")
        score = alpha_beta(game, float("-inf"), float("inf"), False)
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

    move = best_move_alpha_beta(game)
    print("Best move using Alpha-Beta:", move)