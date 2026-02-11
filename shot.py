import pygame
import circleshape
import constants


class Shot(circleshape.CircleShape):
    def __init__(self, x, y, radius):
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
