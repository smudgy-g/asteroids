import pygame
from circleshape import CircleShape
from constants import MISSILE_RADIUS


class Missile(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, MISSILE_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt