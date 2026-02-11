import pygame
import random
import circleshape
import constants
from logger import log_event


class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            surface=screen,
            color="white",
            center=self.position,
            radius=self.radius,
            width=constants.LINE_WIDTH,
        )

    def update(self, dt):
        self.position += dt * self.velocity

    def split(self):
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            self.kill()

        log_event("asteroid_split")

        angle = random.uniform(20, 50)
        new = Asteroid(
            self.position.x,
            self.position.y,
            self.radius - constants.ASTEROID_MIN_RADIUS,
        )
        new.velocity = self.velocity.copy().rotate(angle) * 1.2

        self.radius -= constants.ASTEROID_MIN_RADIUS
        self.velocity.rotate(-angle) * 1.2
