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

        #charge la police utilisé
    def get_font(self, size):
        return pygame.font.Font(self.font_path, size)

        #boucle principale
    def run(self):
        while self.running:
            self.SCREEN.blit(self.BG, (0, 0))
            MENU_MOUSE_POS = pygame.mouse.get_pos()

            PLAY_BUTTON = Button(image=pygame.image.load("../assets/graphics/button.png"), pos=(960, 350),
                                 text_input="PLAY", font=self.get_font(50), base_color="#d7fcd4", hovering_color="White")
            OPTIONS_BUTTON = Button(image=pygame.image.load("../assets/graphics/button.png"), pos=(960, 600),
                                    text_input="OPTIONS", font=self.get_font(50), base_color="#d7fcd4", hovering_color="White")
            QUIT_BUTTON = Button(image=pygame.image.load("../assets/graphics/button.png"), pos=(960, 850),
                                 text_input="QUIT", font=self.get_font(50), base_color="#d7fcd4", hovering_color="White")
            
            #met a jour la couleur du bouton
            for button in [PLAY_BUTTON, OPTIONS_BUTTON, QUIT_BUTTON]:
                button.changeColor(MENU_MOUSE_POS)
                button.update(self.SCREEN)

            #intéraction entre les différents boutons 
            for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                            return "play"
                        if OPTIONS_BUTTON.checkForInput(MENU_MOUSE_POS):
                            return self.options()
                        if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                            return "quit"
                        
            pygame.display.update()
            self.clock.tick(60)


    def options(self):
        while True:
            OPTIONS_MOUSE_POS = pygame.mouse.get_pos()
            self.SCREEN.fill("white")

            Options_text = self.get_font(45).render("This is the OPTIONS screen.", True, "Black")
            Option_rect = Options_text.get_rect(center=(640, 260))
            self.SCREEN.blit(Options_text, Option_rect)

            Option_back = Button(image=None, pos=(640, 460), 
                                  text_input="BACK", font=self.get_font(75), base_color="Black", hovering_color="Green")
            Option_back.changeColor(OPTIONS_MOUSE_POS)
            Option_back.update(self.SCREEN)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if Option_back.checkForInput(OPTIONS_MOUSE_POS):
                        return None  # retour au menu

            pygame.display.update()
            self.clock.tick(60)