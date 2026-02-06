import pygame
import sys
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import (SCREEN_WIDTH)
from constants import (SCREEN_HEIGHT)
from logger import log_state,log_event
from shot import Shot


def main():
    # befor runing the game but needed for game to run 
    runing = True
    pygame.init()
    #groups
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #game objects and classes 
    Player.containers = (updatable,drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    ship = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()
    Shot.containers = (shots, updatable, drawable)
    time = pygame.time.Clock()
    dt = 0
    # for consal info
    print("Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    # the game loop
    while runing:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print(f"FPS were:{dt} befor qwit")
                runing = False
                return
        screen.fill((0,0,0))
        updatable.update(dt)
        for obj in drawable:
            obj.draw(screen)
        # for colisons 
        for asteroid in asteroids:
            hit = asteroid.collides_with(ship)
            if hit == True:
                log_event("player_hit")
                print("Game over!")
                print(f"FPS were:{dt} befor qwit")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
        dt = time.tick(60)/1000
        pygame.display.update()


if __name__ == "__main__":
    main()
