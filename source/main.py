import asyncio

import pygame

from agent import MinimaxAgent
from controller import Controller


async def main():
    game = Controller(
        player_b=None,
        player_w=MinimaxAgent(player="W", depth=5)
    )
    await game.run()


asyncio.run(main())
