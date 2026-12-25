import pygame, sys
from shot import Shot
from player import Player
from asteroid import Asteroid
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from logger import log_state, log_event
from asteroidfield import AsteroidField

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0

    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    
    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)

    AsteroidField1 = AsteroidField()
    player1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while(True):
        
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        dt = clock.tick(60) / 1000
        updatable.update(dt)
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                            log_event("asteroid_shot")
                            asteroid.split()
                            shot.kill()
            if player1.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for dr in drawable:
            dr.draw(screen)

        pygame.display.flip()
      
        
if __name__ == "__main__":
    main()
