import pygame

class Projectile(pygame.sprite.Sprite):

    def __init__(self, *groups):
        super().__init__
        self.velocity = 5
        self.image = pygame.image.load('PygameAssets-main/projectile.png')
        self.rect = self.image.get_rect()
        