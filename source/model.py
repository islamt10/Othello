class OthelloModel:
    EMPTY = " "
    BLACK = "B"
    WHITE = "W"
    SIZE = 8
    DIRECTIONS = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),             (0, 1),
        (1, -1),  (1, 0),    (1, 1),
    ]

    def __init__(self):
        self.grid = [[self.EMPTY for _ in range(8)] for _ in range(8)]
        self.grid[3][3] = self.WHITE
        self.grid[4][4] = self.WHITE
        self.grid[3][4] = self.BLACK
        self.grid[4][3] = self.BLACK
        self.current_player = self.BLACK

    def clone(self):
        new_model = OthelloModel()
        new_model.grid = [row[:] for row in self.grid]
        new_model.current_player = self.current_player
        return new_model

    def _in_bounds(self, row, col):
        return 0 <= row < 8 and 0 <= col < 8

    def _get_flips_in_direction(self, row, col, row_step, col_step, player):
        flips = []
        current_row, current_col = row + row_step, col + col_step
        opponent = self.WHITE if player == self.BLACK else self.BLACK

        while self._in_bounds(current_row, current_col):
            cell = self.grid[current_row][current_col]
            if cell == opponent:
                flips.append((current_row, current_col))
                current_row += row_step
                current_col += col_step
            elif cell == player:
                return flips
            else:
                return []
        return []

    def get_flips(self, row, col, player):
        if not self._in_bounds(row, col) or self.grid[row][col] != self.EMPTY:
            return []

        flips = []
        for row_step, col_step in self.DIRECTIONS:
            flips.extend(
                self._get_flips_in_direction(row, col, row_step, col_step, player)
            )
        return flips

    def get_valid_moves(self, player):
        return [
            (row, col)
            for row in range(self.SIZE)
            for col in range(self.SIZE)
            if self.get_flips(row, col, player)
        ]

    def get_legal_moves(self, player=None):
        if player is None:
            player = self.current_player
        return self.get_valid_moves(player)

    def make_move(self, row, col, player=None):
        if player is None:
            player = self.current_player
        flips = self.get_flips(row, col, player)
        if not flips:
            return False

        self.grid[row][col] = player
        for flip_row, flip_col in flips:
            self.grid[flip_row][flip_col] = player

        opponent = self.WHITE if player == self.BLACK else self.BLACK
        if self.get_valid_moves(opponent):
            self.current_player = opponent
        elif self.get_valid_moves(player):
            self.current_player = player
        else:
            self.current_player = opponent
        return True

    def is_terminal(self):
        return not self.get_valid_moves(self.BLACK) and not self.get_valid_moves(self.WHITE)

    def piece_counts(self):
        black = sum(row.count(self.BLACK) for row in self.grid)
        white = sum(row.count(self.WHITE) for row in self.grid)
        return black, white
