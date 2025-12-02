import pygame
import constants
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
import textwrap
import logger

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(textwrap.dedent(f"""
          Screen width: {SCREEN_WIDTH}
          Screen height: {SCREEN_HEIGHT}
    """))

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Game loop
    while True:
        logger.log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        pygame.display.flip()


if __name__ == "__main__":
    main()
