import pygame
from screen import Screen
import utils
class Player:
    def __init__(self,screen, game):
        self.totalGain = 0
        self.totalDepense = 0
        self.temps_de_jeu = 350.0

        self.argent = 400000000 # argent du joueur
        self.previousArgent = self.argent # nombre d'argent a la frame d'avant 
        self.gemme = 20 # nombre de gemme
        self.previousGemme = self.gemme # nombre de gemme a la frame d'avant
        self.screen:Screen = screen # screen
        self.game = game
        self.nb_country_unlock = 0 # nombre de pays debloqué au total
        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 22) # chargement de la font

        self.hud_image = pygame.image.load("../assets/images/hud/hud.png").convert_alpha()
        self.bg_height = 32*3
        self.bg_width = self.bg_height*160/32-20
        self.hud_image = pygame.transform.scale(self.hud_image, (self.bg_width, self.bg_height))
        self.hud_rect = pygame.Rect(utils.SCREEN_WIDTH-self.bg_width+25, -3, self.bg_width, self.bg_height)

        self.icon_size = 32
        self.gemme_image = pygame.image.load("../assets/images/gemme2.png").convert_alpha()
        self.gemme_image = pygame.transform.scale(self.gemme_image, (self.icon_size, self.icon_size))
        self.gemme_x, self.gemme_y = utils.SCREEN_WIDTH-self.icon_size-30, 10 # pour l'animation
        self.gemme_rect = pygame.Rect( self.gemme_x, self.gemme_y, self.icon_size, self.icon_size)

        self.argent_image = pygame.image.load("../assets/images/money2.png").convert_alpha()
        self.argent_image = pygame.transform.scale(self.argent_image, (self.icon_size, self.icon_size))
        #self.argent_rect = pygame.Rect(self.gemme_rect.left - self.icon_size - 10, 10, self.icon_size, self.icon_size)
        self.argent_rect = pygame.Rect(self.gemme_rect.left - self.icon_size - 120, 10, self.icon_size, self.icon_size)

        self.money_draw() # on dessine l'argent
        self.gemme_draw() # on dessine les gemmes

        self.delta_time = 0.0 # pour generer l'animation des gemmes
        

        #
        # A FAIRE
        # METTRE LE HUD DANS UNE CLASSE A PART
        #
        self.initCo = (0,0) # coordonnée de l'animation
        self.gemmeAnimationList = [] # on stock les gemmes avec le delay de depart 
        self.startAnimation = False

    def getTotalGain(self):
        return self.totalGain
    def getTotalDepense(self):
        return self.totalDepense
    def getTemps_de_jeu(self):
        return self.temps_de_jeu

    def setTemps_de_jeu(self, value):
        self.temps_de_jeu = value
    def set_coin(self, value):
        self.argent = value
    def set_gemme(self, value):
        self.gemme = value

    def setTotalGain(self, value):
        self.totalGain = value

    def setTotalDepense(self, value):
        self.totalDepense = value
    
    def setPaysUnlock(self,value):
        self.nb_country_unlock = value
        
    def get_nb_country_unlock(self):
        return self.nb_country_unlock
    
    def new_country(self):
        self.nb_country_unlock +=1
    
    def get_argent(self):
        return self.argent
    
    def gemme_animation(self):
        animationDelay = 1.5

        for gemme in self.gemmeAnimationList:
            # coordonnées de fin de l'animation, # delay avant de commencer l'animation, # progression
            t= gemme[2]
            normalizad_t = t-gemme[1]/animationDelay
            if normalizad_t <=1:

                if t-gemme[1] >=0:#progression - delay avant de commencer l'animation
                    t_eased = normalizad_t ** 2

                    xi, xf = gemme[0][0], self.gemme_x
                    yi, yf = gemme[0][1], self.gemme_y
                    xpos = xi + (xf - xi) * t_eased

                    # interpolation parabolique
                    # le a pour bien arriver au bon endroit
                    if xi != xf:  # Avoid division by zero
                        a = (yf - yi) / ((xf - xi) ** 2)
                        # a * x² +b
                        ypos = a * (xpos - xi) ** 2 + yi
                    else:
                        # If xi == xf, use linear interpolation for y to avoid issues
                        ypos = yi + (yf - yi) * t_eased
        
                    tempGemme = pygame.Rect(xpos,ypos, self.icon_size,self.icon_size)
                    self.screen.get_display().blit(self.gemme_image, tempGemme)
                    #print(ypos, t_eased)

                t+=self.screen.get_delta_time()/1000
                gemme[2] = t
            else:
                self.gemme+=1
                self.gemmeAnimationList.remove(gemme)





        #while normalizad_t <=1:
        #    normalizad_t = t/animationDelay

        #    t_eased = (normalizad_t)**3* (5 - 2 * normalizad_t)
    
        #    xi, xf = initCo[0], self.gemme_x
        #    yi, yf = initCo[1], self.gemme_y
        #    xpos = xi + (xf - xi) * t_eased
        #    ypos = yi + (yf - yi) * t_eased
    
        #    tempGemme = pygame.Rect(xpos,ypos, self.icon_size,self.icon_size)
        #    self.screen.get_display().blit(self.gemme_image, tempGemme)

        #    print(normalizad_t)

        #    t += self.screen.get_delta_time()/1000



    def depense(self,cout):
        if cout <= self.argent:
            self.argent -= cout
            self.totalDepense += cout
            #print("achat effectué")
            return True
        else:
            #print("argent insuffisant")
            return False

    def gain(self, revenu):
        self.totalGain += revenu
        self.argent += revenu

    def get_gemme(self):
        return self.gemme
    
    def win_gemme(self, gain):
        self.gemme += gain

    def loose_gemme(self, cout):
        if cout <= self.gemme:
            self.gemme -= cout
            #print("achat effectué")
            return True
        else:
            #print("argent insuffisant")
            return False
        
    
    def update(self):

        self.temps_de_jeu += self.screen.get_delta_time()/1000

        self.hud()

        if self.startAnimation ==True: # si on veut commencer l'animation
            if len(self.gemmeAnimationList) > 0: # si on a des gemmes à animer
                self.gemme_animation()# on demarre l'animation
            else:
                self.startAnimation = False
      

    def money_draw(self):
        # cette classe met à l'affichage de la money
        #print("player.py -> money_draw appelé")
        self.argentText = str(int(self.argent))
        self.moneyText = self.font.render(self.argentText, True, (0,0,0)).convert_alpha()
        self.moneyText_rect = self.moneyText.get_rect(topright=(self.argent_rect.left-5, 10))

    def gemme_draw(self):
        # cette classe met à l'affichage des gemmes
        #print("player.py -> gemme_draw appelé")
        self.gemmeText = str(int(self.gemme))
        self.moneyGemmeText = self.font.render(self.gemmeText, True, (0,0,0)).convert_alpha()
        self.moneyGemmeText_rect = self.moneyGemmeText.get_rect(topright=(self.gemme_rect.left-5, 10))

    def hud(self):
        # pour l'optimisation
        # on verifie si l'argent et les gemmes ont été update
        if self.argent != self.previousArgent:
            self.money_draw()
        if self.gemme != self.previousGemme:
            self.gemme_draw()

        self.previousArgent = self.argent
        self.previousGemme = self.gemme

        self.screen.get_display().blit(self.hud_image, self.hud_rect)


        # on a pas le choix que de tout réafficher a chaque fois 
        if self.moneyText and self.moneyText_rect:
            self.screen.get_display().blit(self.moneyText, self.moneyText_rect)
            self.screen.get_display().blit(self.argent_image, self.argent_rect)

        if self.moneyGemmeText and self.moneyGemmeText_rect:
            self.screen.get_display().blit(self.moneyGemmeText, self.moneyGemmeText_rect)
            self.screen.get_display().blit(self.gemme_image, self.gemme_rect)
            
    def playAnimation(self, nbGemme):
        self.startAnimation = True
        self.delta_time = 0.0 # on initialise le temps
        for i in range(nbGemme):
            self.gemmeAnimationList.append([self.game.get_last_click(), 0+0.15*i, 0]) #coordonnées, delay de debut, progression de 0 a animationDelay
        

    

        

