import pygame

from model import OthelloModel


class View:
    WIDTH = 640
    HEIGHT = WIDTH

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Othello")
        self.cell_size = self.WIDTH // OthelloModel.SIZE

    def render(self, model):
        self.screen.fill((30, 100, 55))
        for row in range(OthelloModel.SIZE):
            for col in range(OthelloModel.SIZE):
                rect = pygame.Rect(
                    col * self.cell_size,
                    row * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(self.screen, (35, 145, 75), rect)
                pygame.draw.rect(self.screen, (20, 90, 50), rect, 1)

        for row in range(OthelloModel.SIZE):
            for col in range(OthelloModel.SIZE):
                piece = model.grid[row][col]
                center = (
                    col * self.cell_size + self.cell_size // 2,
                    row * self.cell_size + self.cell_size // 2,
                )
                if piece == OthelloModel.BLACK:
                    pygame.draw.circle(
                        self.screen, (20, 20, 20), center, self.cell_size // 2 - 6
                    )
                elif piece == OthelloModel.WHITE:
                    pygame.draw.circle(
                        self.screen, (245, 245, 245), center, self.cell_size // 2 - 6
                    )
                    pygame.draw.circle(
                        self.screen,
                        (170, 170, 170),
                        center,
                        self.cell_size // 2 - 6,
                        2,
                    )

        if not model.is_terminal():
            if model.current_player == OthelloModel.BLACK:
                hint_color = (20, 20, 20)
            else:
                hint_color = (245, 245, 245)
            for row, col in model.get_valid_moves(model.current_player):
                center = (
                    col * self.cell_size + self.cell_size // 2,
                    row * self.cell_size + self.cell_size // 2,
                )
                pygame.draw.circle(
                    self.screen,
                    hint_color,
                    center,
                    self.cell_size // 2 - 6,
                    3,
                )
