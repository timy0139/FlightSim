import pygame
from country import Country
from player import Player
from sql import Sql
class CountryMenu:
    def __init__(self, screen, country,player):
        self.screen = screen
        self.country:Country|None = country # data du pays a afficher
        self.player:Player = player
        self.show = False # si l'hud est affiché ou pas
        self.width = 400
        self.height = 170 # regle de 3
        self.price = 100000
        self.screen_size = self.screen.get_size()

        self.fontMedium = pygame.font.Font("../assets/fonts/PixelFont.ttf", 20)

        self.fontBig_bold = pygame.font.Font("../assets/fonts/PixelFont.ttf", 36)
        self.fontBig_bold.set_bold(True)

        # toute les fonts


        #UI HUD
        self.bg_image = pygame.image.load("../assets/images/hud/designBoxCountry.png").convert_alpha()
        self.bg_image = pygame.transform.scale(self.bg_image, (self.width, self.height))

        # on centre au milieu de l'ecran
        self.backgroud_rect = pygame.Rect((self.screen_size[0] - self.width) // 2, ((self.screen_size[1] - self.height) // 2)-87, self.width, self.height)


        # icon et bouton necessaire
        self.moneyIcon_image = pygame.image.load("../assets/images/money2.png").convert_alpha()
        self.moneyIconSize = 34
        self.moneyIcon_image = pygame.transform.scale(self.moneyIcon_image, (self.moneyIconSize, self.moneyIconSize))
        self.moneyIcon_rect = pygame.Rect(683, 313, self.moneyIconSize, self.moneyIconSize) 

        self.disabledBuyButton_image = pygame.image.load("../assets/images/disabledButton.png").convert_alpha()
        self.buyButton_image = pygame.image.load("../assets/images/enableButton.png").convert_alpha()
        self.buyButton_height = 60
        self.buyButton_width = self.buyButton_height*76/16
        self.buyButton_image = pygame.transform.scale(self.buyButton_image, (self.buyButton_width, self.buyButton_height))
        self.disabledBuyButton_image = pygame.transform.scale(self.disabledBuyButton_image, (self.buyButton_width, self.buyButton_height))
        self.buyButton_rect = pygame.Rect(((self.screen_size[0] - self.buyButton_width) // 2),300, self.buyButton_width, self.buyButton_height)

    def getShow(self):
        return self.show
    
    def setShow(self, val):
        self.show = val

    def showData(self):
        titre = self.country.getName()

        # nom du pays
        buyTitleText = self.fontBig_bold.render(titre, True, (0,0,0))
        buyTitleText_rect = buyTitleText.get_rect(center=(640, 271))
        
        self.screen.get_display().blit(buyTitleText, buyTitleText_rect)

        #prix du pays
        if self.player.get_nb_country_unlock() == 0:
            self.price = 0
        else:
            self.price = int(100000*(1.5**self.player.get_nb_country_unlock()))

        if self.player.get_argent() >= self.price:
            priceText = self.fontMedium.render(str(self.price), True, (0,0,0))
            self.screen.get_display().blit(self.buyButton_image, self.buyButton_rect)
        else:
            priceText = self.fontMedium.render(str(self.price), True, (150,150,150))
            self.screen.get_display().blit(self.disabledBuyButton_image, self.buyButton_rect)

        priceText_rect = buyTitleText.get_rect(topleft=(564, 315))
        self.screen.get_display().blit(self.moneyIcon_image, self.moneyIcon_rect)
        self.screen.get_display().blit(priceText, priceText_rect)

    def onBuy(self): # toutes les actions a faire quand on achete le pays

        if self.price < self.player.get_argent():
            self.player.depense(self.price)
            # il faut jouer l'animation

            self.player.playAnimation(2) # on joue l'animation de gain de gemme
            #self.player.win_gemme(1)
            self.show = False # on affiche plus le menu
            self.country.setIsBuy(True) # on change l'etat d'achat du pays selectionné
            self.country.set_unlock()
            #for airport in self.country.getAirports(): finalement non, gestion en interne
            #    airport.setShow(True)
            #self.country.gestionApparitionAirport()

            self.player.new_country()




    def handle_button(self, mouse_pos):
        

        if self.buyButton_rect.collidepoint(mouse_pos) and (mouse_pos[0] > self.buyButton_rect.left + 42) and (mouse_pos[0] < self.buyButton_rect.right - 42): # si on appuie sur le bouton d'achat
            self.onBuy()

        elif not self.backgroud_rect.collidepoint(mouse_pos) or (mouse_pos[0] < self.backgroud_rect.left + 38) or (mouse_pos[0] > self.backgroud_rect.right - 38) or (mouse_pos[1] < self.backgroud_rect.top + 32) or (mouse_pos[1] > self.backgroud_rect.bottom - 32): # si pas de collision avec le bg
            self.show = False

    def draw(self):
        self.screen.get_display().blit(self.bg_image, self.backgroud_rect)

        if not self.country.getIsBuy():
            self.showData()


    def update(self):
        if self.show:
            self.draw()


