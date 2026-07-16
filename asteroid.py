from circleshape import CircleShape
import pygame
import random
from logger import log_event
from constants import PLAYER_RADIUS, LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        pygame.sprite.Sprite.kill(self)

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            split_radius = self.radius - ASTEROID_MIN_RADIUS 
            ran_angle = random.uniform(20,50)
            asteroid1 = Asteroid(self.position.x, self.position.y, split_radius)
            asteroid1.velocity = self.velocity.rotate(ran_angle) * 1.2

            asteroid2 = Asteroid(self.position.x, self.position.y, split_radius)
            asteroid2.velocity = self.velocity.rotate(ran_angle*-1) * 1.2