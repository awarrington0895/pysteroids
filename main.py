import textwrap

import pygame

import logger
from constants import FRAME_RATE, SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(
        textwrap.dedent(f"""
          Screen width: {SCREEN_WIDTH}
          Screen height: {SCREEN_HEIGHT}
    """)
    )

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Clock
    clock = pygame.time.Clock()
    dt = 0

    # Player
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Game loop
    while True:
        logger.log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        player.update(dt)
        player.draw(screen)
        pygame.display.flip()
        dt = clock.tick(FRAME_RATE) / 1000


if __name__ == "__main__":
    main()
