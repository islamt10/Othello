import math
import random


class RandomAgent:
    def __init__(self, name="Random"):
        self.name = name
        self.nodes_visited = 0
        self.nodes_evaluated = 0

    def get_move(self, game):
        moves = game.get_valid_moves(game.current_player)
        self.nodes_visited = 1
        self.nodes_evaluated = 1
        if moves:
            return random.choice(moves)
        return None


class MinimaxAgent:
    WEIGHT_MATRIX = [
        [100, -20, 10, 5, 5, 10, -20, 100],
        [-20, -50, -2, -2, -2, -2, -50, -20],
        [10, -2, 1, 1, 1, 1, -2, 10],
        [5, -2, 1, 0, 0, 1, -2, 5],
        [5, -2, 1, 0, 0, 1, -2, 5],
        [10, -2, 1, 1, 1, 1, -2, 10],
        [-20, -50, -2, -2, -2, -2, -50, -20],
        [100, -20, 10, 5, 5, 10, -20, 100],
    ]

    def __init__(self, player="W", depth=3, name=None):
        self.player = player
        self.opponent = "W" if player == "B" else "B"
        self.depth = depth
        self.name = name or "Minimax " + player
        self.nodes_visited = 0
        self.nodes_evaluated = 0
        self.last_score = None

    def evaluate(self, state):
        if state.is_terminal():
            black, white = state.piece_counts()
            my_count = black if self.player == "B" else white
            opponent_count = white if self.player == "B" else black
            if my_count > opponent_count:
                return 10000
            if my_count < opponent_count:
                return -10000
            return 0

        score = 0
        for row in range(8):
            for col in range(8):
                if state.grid[row][col] == self.player:
                    score += self.WEIGHT_MATRIX[row][col]
                elif state.grid[row][col] == self.opponent:
                    score -= self.WEIGHT_MATRIX[row][col]

        my_moves = len(state.get_valid_moves(self.player))
        opponent_moves = len(state.get_valid_moves(self.opponent))
        return score + 5 * (my_moves - opponent_moves)

    def minimax(self, state, depth, maximizing_player, alpha=-math.inf, beta=math.inf):
        self.nodes_visited += 1
        if depth == 0 or state.is_terminal():
            self.nodes_evaluated += 1
            return self.evaluate(state), None

        player = state.current_player
        moves = state.get_valid_moves(player)
        if not moves:
            passed = state.clone()
            passed.current_player = "W" if player == "B" else "B"
            score, _ = self.minimax(
                passed, depth - 1, not maximizing_player, alpha, beta
            )
            return score, None

        best_move = None
        if maximizing_player:
            best_score = -math.inf
            for move in moves:
                next_state = state.clone()
                next_state.make_move(move[0], move[1], player)
                score, _ = self.minimax(
                    next_state,
                    depth - 1,
                    next_state.current_player == self.player,
                    alpha,
                    beta,
                )
                if score > best_score:
                    best_score = score
                    best_move = move
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
            return best_score, best_move

        best_score = math.inf
        for move in moves:
            next_state = state.clone()
            next_state.make_move(move[0], move[1], player)
            score, _ = self.minimax(
                next_state,
                depth - 1,
                next_state.current_player == self.player,
                alpha,
                beta,
            )
            if score < best_score:
                best_score = score
                best_move = move
            beta = min(beta, best_score)
            if beta <= alpha:
                break
        return best_score, best_move

    def get_move(self, game):
        self.nodes_visited = 0
        self.nodes_evaluated = 0
        self.last_score, move = self.minimax(
            game.clone(), self.depth, game.current_player == self.player
        )
        return move
