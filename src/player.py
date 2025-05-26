import pygame
from screen import Screen
class Player:
    def __init__(self,screen):
        self.argent = 2000000000
        self.gemme = 0
        self.screen:Screen = screen
        self.nb_country_unlock = 0
        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 18)

    def get_nb_country_unlock(self):
        return self.nb_country_unlock
    
    def new_country(self):
        self.nb_country_unlock +=1
    
    def get_argent(self):
        return self.argent

    def depense(self,cout):
        if cout <= self.argent:
            self.argent -= cout
            #print("achat effectué")
            return True
        
        else:
            #print("argent insuffisant")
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
            #print("achat effectué")
            return True
        else:
            #print("argent insuffisant")
            return False
        
    
    def update(self):
        self.money_draw()

    def money_draw(self):
        text = "Argent : "+str(self.argent) + "  Gemme:" + str(self.gemme)
        moneyText = self.font.render(text, True, (0,0,0))
        moneyText_rect = moneyText.get_rect(topleft=(10, 10))
        self.screen.get_display().blit(moneyText, moneyText_rect)

