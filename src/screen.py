import pygame
import utils

SHOWFPS = False # constante pour acceder au debut facilement
class Screen:
    def __init__(self):
        self.display = pygame.display.set_mode((utils.SCREEN_WIDTH, utils.SCREEN_HEIGHT)) # initialisation de la page
        pygame.display.set_caption("FlightSim") # nom de la fenetre
        self.clock = pygame.time.Clock() # initialisation de la clock
        self.framerate = 60 # nombre de fps voulu
        self.deltatime = 0.0 # delta time pour avoir une gestion du temps reel

    def update(self):
        # on update la fenetre
        pygame.display.flip() # update toute la fenetre
        #pygame.display.update() # update que certaine region


        # on limite le nombre de fps
        self.clock.tick(self.framerate)

        # a chaque frame, l'hud est supprimé 
        # si on l'enleve ca marche toujours donc je l'ai enlevé mdr
        #self.display.fill((0, 0, 0))

        self.deltatime = self.clock.get_time() # tps depuis la derniere frame

        # on affiche les FPS
        if SHOWFPS:
            fps = self.clock.get_fps()
            print(fps)

    def get_delta_time(self):
        return self.deltatime

    def get_size(self):
        return self.display.get_size()

    def get_display(self):
        return self.display