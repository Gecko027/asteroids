import pygame
import sys
from constants import *
from logger import log_state
from logger import log_event
from player import *
from asteroidfield import *
from shot import *

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # What do????
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    score = 0
    font = pygame.font.SysFont(None, FONT_SIZE)

# Spawns Asteroids
    AsteroidField()
### Game Loop ###
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print(f"Game over! Score: {score}")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split(dt)
                    shot.kill()
                    score += 100
                    

        
        for drawables in drawable:
            drawables.draw(screen)        
        
        text_surface = font.render(f"Score: {score}", True, SCORE_COLOR)
        screen.blit(text_surface, (10, 10))

        pygame.display.flip()
        dt = clock.tick(60) / 1000
##################

if __name__ == "__main__":
    main()
