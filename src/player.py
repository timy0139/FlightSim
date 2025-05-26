import pygame
from screen import Screen
class Player:
    def __init__(self,screen):
        self.argent = 10000000
        self.gemme = 0
        self.screen:Screen = screen

        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 18)


    def get_argent(self):
        return self.argent

    def depense(self,cout):
        if cout <= self.argent:
            self.argent -= cout
            return True
        else:
            return False

    def gain(self, revenu):
        self.argent += revenu


    def get_gemme(self):
        return self.gemme
    
    def win_gemme(self, gain):
        self.gemme += gain

    def loose_gemme(self, cout):
        if self.cout <= self.gemme:
            self.gemme -= cout
            return True
        else:
            return False
        
    
    def update(self):
        self.money_draw()

    def money_draw(self):
        moneyText = self.font.render(str(self.argent), True, (0,0,0))
        moneyText_rect = moneyText.get_rect(topleft=(10, 10))
        self.screen.get_display().blit(moneyText, moneyText_rect)

