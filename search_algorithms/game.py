class TicTacToe:
    def __init__(self, board=None):
        self.board = board if board else [[" " for _ in range(3)] for _ in range(3)]

    def print_board(self):
        for row in self.board:
            print("|".join(row))
            print("-" * 5)

    def available_moves(self):
        moves = []
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == " ":
                    moves.append((i, j))
        return moves

    def make_move(self, row, col, player):
        if self.board[row][col] == " ":
            self.board[row][col] = player
            return True
        return False

    def undo_move(self, row, col):
        self.board[row][col] = " "

    def winner(self):
        lines = []

        lines.extend(self.board)

        for col in range(3):
            lines.append([self.board[0][col], self.board[1][col], self.board[2][col]])

        lines.append([self.board[0][0], self.board[1][1], self.board[2][2]])
        lines.append([self.board[0][2], self.board[1][1], self.board[2][0]])

        for line in lines:
            if line == ["X", "X", "X"]:
                return "X"
            if line == ["O", "O", "O"]:
                return "O"

        return None

    def is_draw(self):
        return self.winner() is None and len(self.available_moves()) == 0

    def is_terminal(self):
        return self.winner() is not None or self.is_draw()

    def evaluate(self):
        win = self.winner()
        if win == "X":
            return 1
        elif win == "O":
            return -1
        return 0