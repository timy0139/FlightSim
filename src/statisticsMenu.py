import pygame
import utils
from screen import Screen
class StatisticsMenu():
    def __init__(self, screen, show=False):
        self.screen:Screen = screen

        # fond du menu
        self.background_height = utils.SCREEN_HEIGHT*0.95
        self.background_width = 41*self.background_height/91
        self.background_image = pygame.image.load("../assets/images/hud/statistics/designBoxSettings.png").convert_alpha()
        self.background_image = pygame.transform.scale(self.background_image, (self.background_width, self.background_height))
        self.x_pos = -self.background_width
        self.background_rect = pygame.Rect(self.x_pos, (utils.SCREEN_HEIGHT-self.background_height)//2, self.background_width, self.background_height)

        # bouton pour allumer
        self.button_size = 56
        self.open_button_image = pygame.image.load("../assets/images/hud/statistics/statisticsIcon.png").convert_alpha()
        self.open_button_image = pygame.transform.scale(self.open_button_image, (self.button_size, self.button_size))
        self.open_button_rect = pygame.Rect(self.background_width+self.x_pos+10, 10, self.button_size, self.button_size)

        self.show = False

        self.animationStatus = 0 # 1 = apparition -1 = disparition, 0 = rien
        self.animationProgress = 0.0



    def getAnimationStatus(self):
        return self.animationStatus

    def apparitionAnimation(self):
        animation_duration = 0.5

        self.animationProgress += self.screen.get_delta_time()/1000
        
        t = min(self.animationProgress/animation_duration, 1.0)
        t_eased = (t)**3* (5 - 2 * t) /3

        xi, xf  = -self.background_width, 0
        xpos = xi + (xf - xi) * t_eased
        self.x_pos = xpos

        self.background_rect = pygame.Rect(self.x_pos, (utils.SCREEN_HEIGHT-self.background_height)//2, self.background_width, self.background_height)
        self.open_button_rect = pygame.Rect(self.background_width+self.x_pos+10, 10, self.button_size, self.button_size)


        if t >= 1.0:
            self.animationStatus = 0
            self.background_rect = pygame.Rect(self.x_pos, (utils.SCREEN_HEIGHT-self.background_height)//2, self.background_width, self.background_height)
            self.open_button_rect = pygame.Rect(self.background_width+self.x_pos+10, 10, self.button_size, self.button_size)



    def disparitionAnimation(self):
        animation_duration = 0.5

        self.animationProgress += self.screen.get_delta_time()/1000
        
        t = min(self.animationProgress/animation_duration, 1.0)
        t_eased = (t)**3* (5 - 2 * t) /3

        xi, xf  = 0,-self.background_width
        xpos = xi + (xf - xi) * t_eased
        self.x_pos = xpos

        self.background_rect = pygame.Rect(self.x_pos, (utils.SCREEN_HEIGHT-self.background_height)//2, self.background_width, self.background_height)
        self.open_button_rect = pygame.Rect(self.background_width+self.x_pos+10, 10, self.button_size, self.button_size)

        if t >= 1.0:
            self.show=False
            self.animationStatus = 0
    

    def handle_click(self, isSkipNotifClicked, mouse_pos):
        if self.open_button_rect.collidepoint(mouse_pos):
            self.show = not self.show
            self.animationStatus = 1 if self.show else -1


        else:
            if self.show and not isSkipNotifClicked:
                self.show = False
                self.animationStatus=-1

    def detect_hover(self, mouse_pos):
        if self.open_button_rect.collidepoint(mouse_pos):
            return True
        return False

    def draw(self):
        self.screen.get_display().blit(self.open_button_image, self.open_button_rect)
        self.screen.get_display().blit(self.background_image, self.background_rect)

    
    def update(self):
        self.draw()


        if self.animationStatus==0:
            self.animationProgress=0.0

        elif self.animationStatus ==1:
            self.apparitionAnimation()
        elif self.animationStatus==-1:
            self.disparitionAnimation()