import asyncio

import pygame

from model import OthelloModel
from view import View


class Controller:
    def __init__(self, player_b=None, player_w=None):
        self.model = OthelloModel()
        self.view = View()
        self.players = {
            OthelloModel.BLACK: player_b,
            OthelloModel.WHITE: player_w,
        }

    def _handle_mouse_click(self, position):
        player = self.players[self.model.current_player]
        if player is not None or self.model.is_terminal():
            return False

        x, y = position
        if not (0 <= x < self.view.WIDTH and 0 <= y < self.view.WIDTH):
            return False

        col = x // self.view.cell_size
        row = y // self.view.cell_size
        return self.model.make_move(row, col)

    def _run_agent_turn(self):
        if self.model.is_terminal():
            return

        color = self.model.current_player
        moves = self.model.get_valid_moves(color)
        if not moves:
            self.model.current_player = "W" if color == "B" else "B"
            return

        player = self.players[color]
        if player is None:
            return

        move = player.get_move(self.model)
        if move is None:
            raise RuntimeError(player.name + " did not return a legal move.")
        if not self.model.make_move(move[0], move[1]):
            raise RuntimeError(player.name + " returned an illegal move.")

    async def run(self):
        running = True
        while running:
            move_made = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    self.model = OthelloModel()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self._handle_mouse_click(event.pos):
                        move_made = True

            if not running:
                break

            if move_made:
                self.view.render(self.model)
                pygame.display.flip()
                await asyncio.sleep(0)

            self._run_agent_turn()
            if self.model.is_terminal():
                black, white = self.model.piece_counts()
                if black > white:
                    result = "Black wins"
                elif white > black:
                    result = "White wins"
                else:
                    result = "Draw"
                pygame.display.set_caption("Othello - " + result)
            else:
                pygame.display.set_caption("Othello")

            self.view.render(self.model)
            pygame.display.flip()
            await asyncio.sleep(0)

