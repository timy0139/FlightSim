# comme les kinders
import pygame

class Country(pygame.sprite.Sprite):
    def __init__(self, map, name, co, coText ,polygon, isBuy=False):
        super().__init__()

        self.map = map
        self.name = name # nom de l'aeroport
        self.price = 5000 # prix d'achat du pays
        self.isBuy = isBuy # si le pays a déjà été acheté
        self.airports = [] # liste des aeroports
        # image du pays
        self.imageClassique = pygame.image.load(f"../assets/images/paysImage/{self.name}.png").convert_alpha()
        self.imageHover = pygame.image.load(f"../assets/images/paysImage/{self.name}Hover.png").convert_alpha()
        self.image=self.imageClassique

        self.co = co # position de l'image (x, y)
        self.coText = coText # position du text 
        # x # y # angle en degre

        self.polygon = polygon # correspond a tous les points formant le polygon

        self.rect = self.image.get_rect()
        self.rect.topleft = self.co

        self.isHover = False # si la souris est sur l'image alors = true


        #affichage du nom du pays
        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 36)


    def drawCountryName(self):
        #affiche le nom du pays

        co_textx, co_texty =self.coText[0]-self.co[0], self.coText[1]-self.co[1]

        rotation = self.coText[2]

        countryNameText = self.font.render(self.name, True, (0, 0, 0))
        countryNameText = pygame.transform.rotate(countryNameText, rotation)
        countryNameText_rect = countryNameText.get_rect(topleft=(co_textx, co_texty)) 
        # les coordonné relative, c'est a dire que si je mets 0,0, alors ce sera pile en haut a gauche du rect de l'image du pays
        # car self.image.blit
        self.image.blit(countryNameText, countryNameText_rect)



    def update(self):
        self.drawCountryName()
        if not self.isBuy:
            if self.isHover:
                self.image = self.imageHover
            else:
                self.image=self.imageClassique
        else:
            self.rect = pygame.Rect(0,0,0,0)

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


    def loadImage(self):
        self.map.group.add(self, layer=1)

    def gestionApparitionAirport(self):
        # 
        # A FAIRE
        # FAIRE APPARAITRE LES AEROPORTS AU FUR ET A MESURE
        #
        if self.isBuy:
            for airport in self.airports:
                airport.setShow(True)