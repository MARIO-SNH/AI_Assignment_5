import random
import math
from copy import deepcopy
from game import TicTacToe


class MCTSNode:
    def __init__(self, game, parent=None, move=None, player="X"):
        self.game = game
        self.parent = parent
        self.move = move
        self.player = player
        self.children = []
        self.visits = 0
        self.wins = 0
        self.untried_moves = game.available_moves()

    def is_fully_expanded(self):
        return len(self.untried_moves) == 0

    def best_child(self, c_param=1.4):
        best_score = float("-inf")
        best_child_node = None

        for child in self.children:
            if child.visits == 0:
                return child

            exploitation = child.wins / child.visits
            exploration = c_param * math.sqrt(math.log(self.visits) / child.visits)
            score = exploitation + exploration

            if score > best_score:
                best_score = score
                best_child_node = child

        return best_child_node


def switch_player(player):
    return "O" if player == "X" else "X"


def select(node):
    while not node.game.is_terminal() and node.is_fully_expanded():
        node = node.best_child()
    return node


def expand(node):
    move = random.choice(node.untried_moves)
    node.untried_moves.remove(move)

    new_game = deepcopy(node.game)
    new_game.make_move(move[0], move[1], node.player)

    child = MCTSNode(
        game=new_game,
        parent=node,
        move=move,
        player=switch_player(node.player),
    )

    node.children.append(child)
    return child


def simulate(game, player):
    temp_game = deepcopy(game)
    current_player = player

    while not temp_game.is_terminal():
        move = random.choice(temp_game.available_moves())
        temp_game.make_move(move[0], move[1], current_player)
        current_player = switch_player(current_player)

    winner = temp_game.winner()

    if winner == "X":
        return 1
    if winner == "O":
        return -1
    return 0


def backpropagate(node, result):
    while node is not None:
        node.visits += 1

        if result == 1:
            node.wins += 1
        elif result == 0:
            node.wins += 0.5

        node = node.parent


def best_move_mcts(game, simulations=1000):
    root = MCTSNode(game, player="X")

    for _ in range(simulations):
        node = select(root)

        if not node.game.is_terminal():
            node = expand(node)

        result = simulate(node.game, node.player)
        backpropagate(node, result)

    if not root.children:
        return None

    best_child_node = max(root.children, key=lambda child: child.visits)
    return best_child_node.move


if __name__ == "__main__":
    demo_game = TicTacToe([
        ["X", "X", " "],
        ["O", " ", " "],
        [" ", "O", " "]
    ])

    print("Current board:")
    demo_game.print_board()

    move = best_move_mcts(demo_game, simulations=1000)
    print("Best move using MCTS:", move)
