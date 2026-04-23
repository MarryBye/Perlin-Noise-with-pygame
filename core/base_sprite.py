import pygame

class BaseSprite(pygame.sprite.Sprite):
    def __init__(self, img, coordinates, size):
        super().__init__()

        self.image = pygame.transform.scale(img, size)
        self.rect = self.image.get_rect()

        self.rect.x, self.rect.y = coordinates

    def draw(self, surface):
        surface.blit(self.image, self.rect)