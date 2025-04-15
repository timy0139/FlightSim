import pygame
import sys
from button import Button

class Menu:
    def __init__(self):
        pygame.init()
        self.SCREEN = pygame.display.set_mode((1920, 1080))
        pygame.display.set_caption("Menu")

        self.BG = pygame.image.load("../assets/graphics/image.png")
        self.clock = pygame.time.Clock()

        self.font_path = "../assets/tiledProject/JeuDeTuile/font.ttf"
        self.running = True

    def get_font(self, size):
        return pygame.font.Font(self.font_path, size)


    def run(self):
        while self.running:
            self.SCREEN.blit(self.BG, (0, 0))
            MENU_MOUSE_POS = pygame.mouse.get_pos()

            PLAY_BUTTON = Button(image=pygame.image.load("../assets/graphics/button.png"), pos=(960, 350),
                                 text_input="PLAY", font=self.get_font(50), base_color="#d7fcd4", hovering_color="White")
            QUIT_BUTTON = Button(image=pygame.image.load("../assets/graphics/button.png"), pos=(960, 850),
                                 text_input="QUIT", font=self.get_font(50), base_color="#d7fcd4", hovering_color="White")
            
            for button in [PLAY_BUTTON, QUIT_BUTTON]:
                button.changeColor(MENU_MOUSE_POS)
                button.update(self.SCREEN)

            for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                            return "play"
                        if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                            return "quit"
                        
            pygame.display.update()
            self.clock.tick(60)