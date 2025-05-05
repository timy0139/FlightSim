import pygame

class AirportMenu:
    def __init__(self, screen, airport):
        self.screen = screen
        self.airport = airport
        self.show = False

        self.width = 500
        self.height = 300

        self.background_color = (255, 255, 255)  
        self.close_button_color = (255, 0, 0)
        self.text_color = (0, 0, 0) 

        self.font = pygame.font.SysFont(None, 24) 

        screen_size = self.screen.get_size()
        self.backgroud_rect = pygame.Rect((screen_size[0] - self.width) // 2, (screen_size[1] - self.height) // 2, self.width, self.height)


        self.close_button_size = 32
        self.close_button_rect = pygame.Rect((self.backgroud_rect.right-self.close_button_size), (self.backgroud_rect.top-self.close_button_size+32), self.close_button_size, self.close_button_size)

        try:
            self.close_button_image = pygame.image.load("../assets/images/close_button.png").convert_alpha()
            self.close_button_image = pygame.transform.scale(self.close_button_image, (self.close_button_size, self.close_button_size))
        except:
            self.close_button_image = pygame.Surface((self.close_button_size, self.close_button_size), pygame.SRCALPHA)
            self.close_button_image.fill(self.close_button_color)

    def draw(self):

        pygame.draw.rect(self.screen.get_display(), self.background_color, self.backgroud_rect)

        self.screen.get_display().blit(self.close_button_image, self.close_button_rect)


        #self.screen.get_display().blit(self.close_button_image, self.close_button_rect)


    def close(self, mouse_pos):
        
        if not self.show:
            return False
        
        if self.close_button_rect.collidepoint(mouse_pos): # si collision avec le bouton rouge
            self.show = False
            return True
        if not self.backgroud_rect.collidepoint(mouse_pos): # si pas de collision avec le bg
            self.show = False
            return True
        
        return False
    
    def update(self):
        if self.show:
            self.draw()