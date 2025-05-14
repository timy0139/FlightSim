import pygame
import utils

class Screen:
    def __init__(self):
        self.display = pygame.display.set_mode((utils.SCREEN_WIDTH, utils.SCREEN_HEIGHT))
        pygame.display.set_caption("FlightSim")
        self.clock = pygame.time.Clock()
        self.framerate = 120
        self.deltatime = 0.0

    def update(self):
        pygame.display.flip()
        pygame.display.update()
        self.clock.tick(self.framerate)
        self.display.fill((0, 0, 0))
        self.deltatime = self.clock.get_time() # tps depuis la derniere frame
        #print(self.deltatime)

    def get_delta_time(self):
        return self.deltatime

    def get_size(self):
        return self.display.get_size()

    def get_display(self):
        return self.display