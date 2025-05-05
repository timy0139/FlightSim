import pygame
import sys
from button import Button
from screen import Screen

class Menu:
    def __init__(self, screen: Screen):
        self.screen = screen  
        self.display = screen.get_display()
        self.clock = screen.clock

        self.BG = pygame.image.load("../assets/graphics/image.png")
        self.font_path = "../assets/tiledProject/JeuDeTuile/font.ttf"
        self.running = True

    def get_font(self, size):
        return pygame.font.Font(self.font_path, size)

    def run(self):
        while self.running:
            self.display.blit(self.BG, (0, 0))
            MENU_MOUSE_POS = pygame.mouse.get_pos()

            PLAY_BUTTON = Button(image=pygame.image.load("../assets/graphics/bouton.png"), pos=(640, 250),
                                 text_input="PLAY", font=self.get_font(50), base_color="#d7fcd4", hovering_color="White")
            OPTIONS_BUTTON = Button(image=pygame.image.load("../assets/graphics/bouton.png"), pos=(640, 400),
                                    text_input="OPTIONS", font=self.get_font(50), base_color="#d7fcd4", hovering_color="White")
            QUIT_BUTTON = Button(image=pygame.image.load("../assets/graphics/bouton.png"), pos=(640, 650),
                                 text_input="QUIT", font=self.get_font(50), base_color="#d7fcd4", hovering_color="White")
            
            for button in [PLAY_BUTTON, OPTIONS_BUTTON, QUIT_BUTTON]:
                button.changeColor(MENU_MOUSE_POS)
                button.update(self.display)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1 :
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
            self.display.fill("white")

            Options_text = self.get_font(45).render("This is the OPTIONS screen.", True, "Black")
            Option_rect = Options_text.get_rect(center=(640, 260))
            self.display.blit(Options_text, Option_rect)

            Option_back = Button(image=pygame.image.load("../assets/graphics/bouton.png"), pos=(640, 400),
                                 text_input="OPTIONS", font=self.get_font(50), base_color="#d7fcd4", hovering_color="White")
            Option_back.changeColor(OPTIONS_MOUSE_POS)
            Option_back.update(self.display)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1 :
                        if Option_back.checkForInput(OPTIONS_MOUSE_POS):
                            return None

            pygame.display.update()
            self.clock.tick(60)

    def pause_menu(self):
        paused = True
        display = self.screen.get_display()  # Récupère l'écran principal

        while paused:
            display.fill((30, 30, 30))  # Fond sombre pour le menu pause
            PAUSE_MOUSE_POS = pygame.mouse.get_pos()

            PAUSE_TEXT = self.get_font(80).render("PAUSE", True, "#ffffff")
            PAUSE_RECT = PAUSE_TEXT.get_rect(center=(640, 150))
            display.blit(PAUSE_TEXT, PAUSE_RECT)

            CONTINUE_BUTTON = Button(image=pygame.image.load("../assets/graphics/bouton.png"), pos=(640, 300),
                                    text_input="CONTINUE", font=self.get_font(60), base_color="#d7fcd4", hovering_color="White")
            BACK_TO_MENU_BUTTON = Button(image=pygame.image.load("../assets/graphics/bouton.png"), pos=(640, 450),
                                        text_input="MENU", font=self.get_font(60), base_color="#d7fcd4", hovering_color="White")

            for button in [CONTINUE_BUTTON, BACK_TO_MENU_BUTTON]:
                button.changeColor(PAUSE_MOUSE_POS)
                button.update(display)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1 :
                        if CONTINUE_BUTTON.checkForInput(PAUSE_MOUSE_POS):
                            paused = False  # Reprendre le jeu
                        if BACK_TO_MENU_BUTTON.checkForInput(PAUSE_MOUSE_POS):
                            return "menu"  # Retourner au menu principal

            pygame.display.update()
            self.clock.tick(60)