import pygame
from Game import Game
pygame.init()


# générer la fenêtre de jeu
pygame.display.set_caption('Comet fall Game')
screen = pygame.display.set_mode((1080, 720))


background = pygame.image.load('PygameAssets-main/bg.jpg')

#charger le jeu
game = Game()


#running = fenetre active
running = True


# boucle tant que running = true
while running:
    #appliquer l'arriere plan
    screen.blit(background, (0, -200))

    #appliquer l'image du joueur
    screen.blit(game.player.image, (game.player.rect))

    game.player.all_projectile.draw(screen)

    #vérifier si les touches sont Q et D
    if game.pressed.get(pygame.K_d) and game.player.rect.x + game.player.rect.width < screen.get_width():
        game.player.move_right()
    elif game.pressed.get(pygame.K_q) and game.player.rect.x > 0:
        game.player.move_left()

    #mettre à jour l'écran
    pygame.display.flip()

    #si le joueur ferme la fenêtre
    for event in pygame.event.get():
        #vérifier que l'event est la fermeture de la fenetre
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
        
        #détecter si le joueur lache un touche
        elif event.type == pygame.KEYDOWN:
            game.pressed[event.key] = True

            if event.key == pygame.K_SPACE:
                game.player.launch_projectile()


        elif event.type == pygame.KEYUP:
            game.pressed[event.key] = False