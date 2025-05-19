import pygame

class PlaneMenu:
    def __init__(self, screen, plane, isShow=False):
        self.screen = screen
        self.plane = plane
        self.show = isShow

        self.height = 550
        self.width = (self.height*112)/144

        self.screen_size = self.screen.get_size()

        self.bg_image = pygame.image.load("../assets/images/hud/designBoxPlane.png").convert_alpha()
        self.backgroud_rect = pygame.Rect((self.screen_size[0] - self.width) // 2, ((self.screen_size[1] - self.height) // 2)-10, self.width, self.height)
        self.bg_image = pygame.transform.scale(self.bg_image, (self.width, self.height))


    def draw(self):
        self.screen.get_display().blit(self.bg_image, self.backgroud_rect)

    def handle_button(self, mouse_pos):
        if not self.backgroud_rect.collidepoint(mouse_pos): # si pas de collision avec le bg
            self.show = False
        

    def update(self):
        if self.show:
            self.draw()