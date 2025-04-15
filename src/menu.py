import pygame
import sys

class Menu:
    def __init__(self):
        pygame.init()
        self.SCREEN = pygame.display.set_mode((1920, 1080))
        pygame.display.set_caption("Menu")

        self.BG = pygame.image.load("../assets/tiledProject/map/image.png")
        self.clock = pygame.time.Clock()

        self.font_path = "../assets/font.ttf"
        self.running = True


    def run(self):
        self.SCREEN.blit(self.BG, (0, 0))
        MENU_MOUSE_POS = pygame.mouse.get_pos()

        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()