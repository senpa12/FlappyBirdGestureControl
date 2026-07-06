import pygame
from settings import *

class Bird:

    def __init__(self):

        self.x = 100
        self.y = 300

        self.velocity = 0

        # Load gambar burung
        self.image = pygame.image.load(
            "assets/images/bird.png"
        ).convert_alpha()

        # Resize gambar
        self.image = pygame.transform.scale(
            self.image,
            (50, 50)
        )

    def flap(self):

        self.velocity = FLAP_POWER

    def update(self):

        self.velocity += GRAVITY
        self.y += self.velocity

    def draw(self, screen):

        screen.blit(
            self.image,
            (
                self.x - self.image.get_width() // 2,
                self.y - self.image.get_height() // 2
            )
        )

    def get_rect(self):

        rect = self.image.get_rect()

        rect.center = (
            int(self.x),
            int(self.y)
        )

        return rect