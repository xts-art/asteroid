from circleshape import CircleShape
from constants import LINE_WIDTH
import pygame

class Shot(CircleShape):
    def __init__(self, x: float, y: float, SHOT_RADIUS: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity * dt
   
