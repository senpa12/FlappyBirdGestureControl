import pygame
import random
from settings import *

class Pipe:

    def __init__(self):

        self.x = WIDTH

        self.gap = 180

        self.height = random.randint(
            80,
            HEIGHT - GROUND_HEIGHT - self.gap - 100
        )

        self.speed = PIPE_SPEED

        self.passed = False

        # Load gambar pipa
        self.image = pygame.image.load(
            "assets/images/pipe.png"
        ).convert_alpha()

        # Resize pipa
        self.image = pygame.transform.scale(
            self.image,
            (180, 450)
        )

        self.width = self.image.get_width()

    def update(self):

        self.x -= self.speed

        if self.x < -self.width:

            self.x = WIDTH

            self.height = random.randint(
                80,
                200
            )

            self.passed = False

    def draw(self, screen):

        # Pipa atas (dibalik)
        top_pipe = pygame.transform.flip(
            self.image,
            False,
            True
        )

        screen.blit(
            top_pipe,
            (
                self.x,
                self.height - top_pipe.get_height()
            )
        )

        # Pipa bawah
        screen.blit(
            self.image,
            (
                self.x,
                self.height + self.gap
            )
        )

    def get_top_rect(self):

        return pygame.Rect(
            self.x + 65,
            self.height - self.image.get_height(),
            self.image.get_width() - 130,
            self.image.get_height() - 30
        )

    def get_bottom_rect(self):

        return pygame.Rect(
            self.x + 65,
            self.height + self.gap + 30,
            self.image.get_width() - 130,
            self.image.get_height() - 30
        )