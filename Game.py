import pygame
from Player import Player

#class qui représente notre jeu

class Game:

    def __init__(self):
        #générer le joueur
        self.player = Player()
        self.pressed = {}
