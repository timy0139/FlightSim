import pygame

class Airport(pygame.sprite.Sprite):
    def __init__(self, x, y, name="Airport1"):
        super().__init__()
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (0, 0, 255), (10, 10), 10)
        self.rect = self.image.get_rect(center=(x, y))
        self.name = name
