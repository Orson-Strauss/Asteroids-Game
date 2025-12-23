import pygame
import constants
import player as p
from logger import log_state

SCREEN_WIDTH = constants.SCREEN_WIDTH
SCREEN_HEIGHT = constants.SCREEN_HEIGHT
dt = 0
clock = pygame.time.Clock()

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Create Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # Add Classes to respective groups
    p.Player.containers = (updatable, drawable)

    # Create player object
    player = p.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        dt = clock.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")

        updatable.update(dt)

        for item in drawable:
            item.draw(screen)

        pygame.display.flip()

        


if __name__ == "__main__":
    main()
