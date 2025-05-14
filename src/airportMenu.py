import pygame
from button import Button

class AirportMenu:
    def __init__(self, screen, airport):
        self.screen = screen
        self.airport = airport
        self.show = False

        self.width = 550
        self.height = 680

        self.background_color = (255, 255, 255)  
        self.close_button_color = (255, 0, 0)
        self.text_color = (0, 0, 0) 

        self.font = pygame.font.SysFont(None, 24) 

        screen_size = self.screen.get_size()

        self.bg1_image = pygame.image.load("../assets/images/hud/designBoxAirport.png").convert_alpha()
        self.bg2_image = pygame.image.load("../assets/images/hud/designBoxAirport2.png").convert_alpha()

        self.backgroud_rect = pygame.Rect((screen_size[0] - self.width) // 2, (screen_size[1] - self.height) // 2, self.width, self.height)
        self.bg1_image = pygame.transform.scale(self.bg1_image, (self.width, self.height))
        self.bg2_image = pygame.transform.scale(self.bg2_image, (self.width, self.height))


        self.btnPage1_rect = pygame.Rect(457, 115, 100, 75)
        self.btnPage2_rect = pygame.Rect(575, 120, 100, 70)


        #self.close_button_size = 32
        #self.close_button_rect = pygame.Rect((self.backgroud_rect.right-self.close_button_size), (self.backgroud_rect.top-self.close_button_size+32), self.close_button_size, self.close_button_size)

        #try:
        #    self.close_button_image = pygame.image.load("../assets/images/close_button.png").convert_alpha()
        #    self.close_button_image = pygame.transform.scale(self.close_button_image, (self.close_button_size, self.close_button_size))
        #except:
        #    self.close_button_image = pygame.Surface((self.close_button_size, self.close_button_size), pygame.SRCALPHA)
        #    self.close_button_image.fill(self.close_button_color)
        self.bg_image = self.bg1_image

    def draw(self):

        self.screen.get_display().blit(self.bg_image, self.backgroud_rect)
        #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), self.btnPage1_rect)
        #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), self.btnPage2_rect)

        #self.screen.get_display().blit(self.close_button_image, self.close_button_rect)
        


        #self.screen.get_display().blit(self.close_button_image, self.close_button_rect)


    def handle_button(self, mouse_pos):
        

        #if self.close_button_rect.collidepoint(mouse_pos): # si collision avec le bouton rouge
        #    self.show = False
        #    return True
        if not self.backgroud_rect.collidepoint(mouse_pos): # si pas de collision avec le bg
            print("djhjh")
            self.show = False

        if self.btnPage1_rect.collidepoint(mouse_pos):
            self.bg_image = self.bg1_image

        if self.btnPage2_rect.collidepoint(mouse_pos):
            self.bg_image = self.bg2_image


    
    def update(self):
        if self.show:
            self.draw()