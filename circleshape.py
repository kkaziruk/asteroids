import pygame
from constants import ASTEROID_MAX_RADIUS, SCREEN_HEIGHT, SCREEN_WIDTH

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # sub-classes must override
        pass

    def update(self, dt):
        # sub-classes must override
        pass

    def remove_if_off_screen(self):
        # Asteroids of every size spawn ASTEROID_MAX_RADIUS outside the screen.
        margin = ASTEROID_MAX_RADIUS + self.radius
        if not (
            -margin <= self.position.x <= SCREEN_WIDTH + margin
            and -margin <= self.position.y <= SCREEN_HEIGHT + margin
        ):
            self.kill()

    def collision(self, other):
        if self.position.distance_to(other.position) <= self.radius + other.radius:
            return True
        return False
