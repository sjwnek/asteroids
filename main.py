import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt: float = 0.0
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2) #starts player in the middle of the screen
    while True:
        dt = clock.tick(60) / 1000.0
#        print(dt)
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        player.update(dt)
        screen.fill("black")
        player.draw(screen)
        pygame.display.flip()
#    print(f"Starting Asteroids with pygame version: {pygame.version.ver}") - Becaues these are after an infinite loop, they will never be printed. If you want to see them, move them before the while loop.
#    print(f"Screen width: {SCREEN_WIDTH}")
#    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
