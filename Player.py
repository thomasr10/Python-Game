import pygame
from Projectile import Projectile

#créer une class qui représente notre joueur

class Player(pygame.sprite.Sprite): 

    def __init__(self):
        super().__init__()
        self.health = 100
        self.max_health = 100
        self.attack = 10
        self.velocity = 1
        self.all_projectile = pygame.sprite.Group()
        self.image = pygame.image.load('PygameAssets-main/player.png')
        self.rect = self.image.get_rect()
        self.rect.x = 400
        self.rect.y = 720
        

    def launch_projectile(self):
        projectile = Projectile()
        self.all_projectile.add(projectile)


    def move_right(self):
        self.rect.x += self.velocity


    def move_left(self):
        self.rect.x -= self.velocity