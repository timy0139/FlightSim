import pygame
from screen import Screen
class Player:
    def __init__(self,screen):
        self.argent = 2000000000 # argent du joueur
        self.previousArgent = self.argent # nombre d'argent a la frame d'avant 
        self.gemme = 0 # nombre de gemme
        self.previousGemme = self.gemme # nombre de gemme a la frame d'avant
        self.screen:Screen = screen # screen
        self.nb_country_unlock = 0 # nombre de pays debloqué au total
        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 18) # chargement de la font
        self.money_draw() # on dessine l'argent
        self.gemme_draw() # on dessine les gemmes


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
        # pour l'optimisation
        # on verifie si l'argent et les gemmes ont été update
        if self.argent != self.previousArgent:
            self.money_draw()
        if self.gemme != self.previousGemme:
            self.gemme_draw()

        self.previousArgent = self.argent
        self.previousGemme = self.gemme

        # on a pas le choix que de tout réafficher a chaque fois 
        if self.moneyText and self.moneyText_rect:
            self.screen.get_display().blit(self.moneyText, self.moneyText_rect)
        if self.moneyGemmeText and self.moneyGemmeText_rect:
            self.screen.get_display().blit(self.moneyGemmeText, self.moneyGemmeText_rect)

    def money_draw(self):
        # cette classe met à l'affichage de la money
        #print("player.py -> money_draw appelé")
        self.argentText = "Argent : "+str(self.argent)
        self.moneyText = self.font.render(self.argentText, True, (0,0,0)).convert_alpha()
        self.moneyText_rect = self.moneyText.get_rect(topleft=(10, 10))

    def gemme_draw(self):
        # cette classe met à l'affichage des gemmes
        #print("player.py -> gemme_draw appelé")
        self.gemmeText = " Gemme :" + str(self.gemme)
        self.moneyGemmeText = self.font.render(self.gemmeText, True, (0,0,0)).convert_alpha()
        self.moneyGemmeText_rect = self.moneyGemmeText.get_rect(topleft=(300, 10))

