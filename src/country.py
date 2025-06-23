# comme les kinders
import pygame
from sql import Sql

class Country(pygame.sprite.Sprite):
    def __init__(self, map, name, co, coText, polygon, isBuy=False, showFullText=True, personalizedText="", personalizedTextSize=36, airportManager=None, id=0):
        super().__init__()

        self.map = map
        self.name = name # nom de l'aeroport
        self.id = id #id de la Data base
        self.isBuy = isBuy # si le pays a déjà été acheté
        self.lastBuyStatus = self.isBuy # pour detecter le moment pile où le pays sera acheter afin de lancer une fonction une seule fois
        self.unlock = 0
        self.airports = [] # liste des aeroports
        # image du pays
        self.imageClassique = pygame.image.load(f"../assets/images/paysImage/{self.name}.png").convert_alpha()
        self.imageHover = pygame.image.load(f"../assets/images/paysImage/{self.name}Hover.png").convert_alpha()
        self.image=self.imageClassique

        self.co = co # position de l'image (x, y)
        self.coText = coText # position du text 
        # x # y # angle en degre

        self.showFullText= showFullText # pour certain pays, on affiche pas forcement son nom si il est trop petit
        self.personalizedText=personalizedText # pour certain pays, on affiche pas forcement le texte en entier, par exemple pour le luxembourg : Lux
        self.personalizedTextSize = personalizedTextSize # pour certain pays, on affiche un text plus petit


        self.polygon = polygon # correspond a tous les points formant le polygon

        self.rect = self.image.get_rect()
        self.rect.topleft = self.co

        self.isHover = False # si la souris est sur l'image alors = true


        self.airportManager = airportManager # airport manager pour ajouter les aeroports

        self.screen = self.map.getScreen()

        self.startTimer = self.isBuy # le timer sera a faire apparaitre les avions au fur et a mesure
        self.deltatime = 0 # utile pour faire apparaitre les avions. a partir du moment où le pays est acheté, alors on increment le delta time et toutes les X sec, on fait apparaitre un nouvel aeroport
        self.indexAirport = 0 # cet index sert a savoir quelle sera le prochain aeroport a faire apparaitre

        #affichage du nom du pays
        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", self.personalizedTextSize)


        self.lastIsHoverState = self.isHover # on a besoin de variables afin d'avoir les etats precedents car on draw a chaque fois alors qu'on veut update le draw seulement si necessaire
        self.setUpCountryText()

        self.drawCountryName()
        #print(self.name)


    def resetRect(self):
        self.image = self.imageClassique
        self.rect = self.image.get_rect()
        self.rect.topleft = self.co

    def setIndexAirport(self, val):
        self.indexAirport = val


    def get_id(self):
        return self.id

    def get_unlock(self):
        return self.unlock
    
    def set_unlock(self):
        self.unlock = 1

    def set_lock(self):
        self.unlock = 0

    def setUpCountryText(self):
        co_textx, co_texty =self.coText[0]-self.co[0], self.coText[1]-self.co[1]
        rotation = self.coText[2]
        name = self.name
        if not self.showFullText:
            name = self.personalizedText

        # les coordonné relative, c'est a dire que si je mets 0,0, alors ce sera pile en haut a gauche du rect de l'image du pays
        # car self.image.blit
        countryNameText = self.font.render(name, True, (0, 0, 0))#.convert_alpha()
        self.countryNameText = pygame.transform.rotate(countryNameText, rotation).convert_alpha()
        self.countryNameText_rect = countryNameText.get_rect(topleft=(co_textx, co_texty)) 

        

    def drawCountryName(self):
        #affiche le nom du pays

        self.image.blit(self.countryNameText, self.countryNameText_rect)



    def update(self):
        if (self.isHover != self.lastIsHoverState) or (self.isBuy != self.lastBuyStatus) :
            if not self.isBuy:

                if self.isHover:
                    self.image = self.imageHover
                else:
                    self.image=self.imageClassique

                # a la fin car on veut mettre par dessus l'image
                self.drawCountryName()

            else:
                self.rect = pygame.Rect(0,0,0,0)



        if self.lastBuyStatus != self.isBuy and self.isBuy == True:
            self.startTimer = True
            self.gestionApparitionAirport()
            self.gestionApparitionAirport()#si possible apparition de dux aeroports au débloquage



        if self.isBuy:
            if self.indexAirport < len(self.airports) and self.startTimer: # si il y a toujours des pays a afficher
                self.deltatime += self.screen.get_delta_time()

            if self.deltatime > 15000: # = 3 sec
                self.gestionApparitionAirport()


        self.lastBuyStatus = self.isBuy
        self.lastIsHoverState = self.isHover



    def getPolygon(self):
        return self.polygon
    
    def getAirports(self):
        return self.airports
    
    def getName(self):
        return self.name
    def getPrice(self):
        return self.price
    
    def setIsBuy(self, val):
        self.isBuy = val

    def getIsBuy(self):
        return self.isBuy

    def updateAirportApparition(self):
        if self.isBuy:
            
            for airport in self.airports:
                airport.setShow(True)

    def setIsHover(self, val):
        self.isHover=val

    def addAiport(self, airport):
        self.airports.append(airport)


    def gestionApparitionAirport(self):

        if self.isBuy:
            if self.indexAirport < len(self.airports):
                airport = self.airports[self.indexAirport]
                airport.set_unlock()
                airport.setShow(True)
                self.airportManager.addUnloackedAirports(airport)
                self.indexAirport += 1
                self.deltatime = 0
