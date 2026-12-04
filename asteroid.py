from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            self.angle = random.uniform(20, 50)
            velocity_1 = self.velocity.rotate(self.angle)
            velocity_2 = self.velocity.rotate(-self.angle)
            old_radius = self.radius
            self.new_radius = old_radius - ASTEROID_MIN_RADIUS
            new_asteroid_1 = Asteroid(self.position.x, self.position.y, self.new_radius)
            new_asteroid_1.velocity = velocity_1 * 1.2
            new_asteroid_2 = Asteroid(self.position.x,self.position.y,self.new_radius)
            new_asteroid_2.velocity = velocity_2 * 1.2
