import unittest

from game import TicTacToe
from minimax import best_move_minimax
from alphabeta import best_move_alpha_beta
from heuristic_ab import best_move_heuristic_ab
from mcts import best_move_mcts


class TestSearchAlgorithms(unittest.TestCase):

    def test_winner_detection(self):
        game = TicTacToe([
            ["X", "X", "X"],
            ["O", " ", "O"],
            [" ", " ", " "]
        ])

        self.assertEqual(game.winner(), "X")

    def test_available_moves(self):
        game = TicTacToe([
            ["X", "O", "X"],
            [" ", "O", " "],
            [" ", " ", "X"]
        ])

        self.assertEqual(len(game.available_moves()), 4)

    def test_minimax_winning_move(self):
        game = TicTacToe([
            ["X", "X", " "],
            ["O", "O", " "],
            [" ", " ", " "]
        ])

        self.assertEqual(best_move_minimax(game), (0, 2))

    def test_alpha_beta_winning_move(self):
        game = TicTacToe([
            ["X", "X", " "],
            ["O", "O", " "],
            [" ", " ", " "]
        ])

        self.assertEqual(best_move_alpha_beta(game), (0, 2))

    def test_minimax_and_alpha_beta_same(self):
        game = TicTacToe([
            ["X", "X", " "],
            ["O", "O", " "],
            [" ", " ", " "]
        ])

        self.assertEqual(best_move_minimax(game), best_move_alpha_beta(game))

    def test_heuristic_returns_legal_move(self):
        game = TicTacToe([
            ["X", " ", " "],
            ["O", "X", " "],
            [" ", " ", "O"]
        ])

        move = best_move_heuristic_ab(game, depth=3)
        self.assertIn(move, game.available_moves())

    def test_mcts_returns_legal_move(self):
        game = TicTacToe([
            ["X", "X", " "],
            ["O", " ", " "],
            [" ", "O", " "]
        ])

        move = best_move_mcts(game, simulations=300)
        self.assertIn(move, game.available_moves())


if __name__ == "__main__":
    unittest.main()
