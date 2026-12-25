from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame, random
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_num = random.uniform(20,50)
            v1 = self.velocity.rotate(random_num)
            v2 = self.velocity.rotate(-random_num)    
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            v1Asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            v2Asteroid = Asteroid(self.position.x, self.position.y , new_radius)
            v1Asteroid.velocity = v1 * 1.2
            v2Asteroid.velocity = v2 * 1.2
