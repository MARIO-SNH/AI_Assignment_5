from game import TicTacToe


def heuristic_score(game):
    score = 0
    lines = []

    lines.extend(game.board)

    for col in range(3):
        lines.append([game.board[0][col], game.board[1][col], game.board[2][col]])

    lines.append([game.board[0][0], game.board[1][1], game.board[2][2]])
    lines.append([game.board[0][2], game.board[1][1], game.board[2][0]])

    for line in lines:
        if line.count("X") == 2 and line.count(" ") == 1:
            score += 5
        if line.count("X") == 1 and line.count(" ") == 2:
            score += 1
        if line.count("O") == 2 and line.count(" ") == 1:
            score -= 5
        if line.count("O") == 1 and line.count(" ") == 2:
            score -= 1

    if game.board[1][1] == "X":
        score += 3
    elif game.board[1][1] == "O":
        score -= 3

    return score


def heuristic_alpha_beta(game, depth, alpha, beta, is_maximizing):
    if game.is_terminal():
        return game.evaluate() * 100

    if depth == 0:
        return heuristic_score(game)

    if is_maximizing:
        best_score = float("-inf")

        for row, col in game.available_moves():
            game.make_move(row, col, "X")
            score = heuristic_alpha_beta(game, depth - 1, alpha, beta, False)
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
            score = heuristic_alpha_beta(game, depth - 1, alpha, beta, True)
            game.undo_move(row, col)

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score


def best_move_heuristic_ab(game, depth=3):
    best_score = float("-inf")
    move = None

    for row, col in game.available_moves():
        game.make_move(row, col, "X")
        score = heuristic_alpha_beta(game, depth - 1, float("-inf"), float("inf"), False)
        game.undo_move(row, col)

        if score > best_score:
            best_score = score
            move = (row, col)

    return move


if __name__ == "__main__":
    game = TicTacToe([
        ["X", " ", " "],
        ["O", "X", " "],
        [" ", " ", "O"]
    ])

    print("Current board:")
    game.print_board()

    move = best_move_heuristic_ab(game, depth=3)
    print("Best move using Heuristic Alpha-Beta:", move)