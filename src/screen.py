import pygame
import utils

class Screen:
    def __init__(self):
        self.display = pygame.display.set_mode((utils.SCREEN_WIDTH, utils.SCREEN_HEIGHT))
        pygame.display.set_caption("FlightSim")
        self.clock = pygame.time.Clock()
        self.framerate = 60
        self.deltatime = 0.0

        #self.font = pygame.font.SysFont("Arial", 18) # pour afficher les fps
        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 32)

    def update(self):
        pygame.display.flip()
        pygame.display.update()
        self.clock.tick(self.framerate)
        self.display.fill((0, 0, 0))
        self.deltatime = self.clock.get_time() # tps depuis la derniere frame
        #print(self.deltatime)

        # on affiche les FPS
        fps = self.clock.get_fps()
        #print(fps)

    def get_delta_time(self):
        return self.deltatime

    def get_size(self):
        return self.display.get_size()

    def get_display(self):
        return self.display