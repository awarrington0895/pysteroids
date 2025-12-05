import textwrap
import sys

import pygame

import logger
from constants import FRAME_RATE, SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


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

    # Object groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)

    # Instantiate game objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    # Game loop
    while True:
        logger.log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        # Update/draw stage
        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                logger.log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    logger.log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        for game_object in drawable:
            game_object.draw(screen)

        # Loop finalize
        pygame.display.flip()
        dt = clock.tick(FRAME_RATE) / 1000


if __name__ == "__main__":
    main()
