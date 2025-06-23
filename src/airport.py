import pygame
import random
from touristGroup import TouristGroup
from touristGestion import TouristGestion
from sql import Sql
import json
from airportName import AirportName


class Airport(pygame.sprite.Sprite):
    def __init__(self,id, x, y, screen, name="Airport1",country_name="France", airport_manager=None, attractivity = 1):
        super().__init__()

        self.x = x
        self.y = y
        self.id = id
        self.unlock = 0

        self.name:str = name
        self.country_name=country_name
        self.level:int = 1
        self.levelMax:int = 5
        self.attractivity: float=attractivity

        #lecture du fichier json
        with open("game_data.json") as f:
            data = json.load(f)
        airport_data = data["airport"]

        #les clefs sont des strings donc on les convertit
        self.capacity = {int(clef): value for clef, value in airport_data["capacity"].items()}
        self.upgrade_price = {int(clef): value for clef, value in airport_data["upgrade_price"].items()}

        self.population:int = 0
        self.tourists = []


        self.airport_manager = airport_manager

        self.screen = screen


        self.time = 0.0
        self.deltatimeBetweenAddPpl = 2
        self.addPplCsteFactor = 2

                               #vert     #vert vers orange  #orange clair #orange foncé  #rouge     #rouge foncé   #noir
        self.colorPalette = [(11,163,78), (130, 184, 15),   (255,146,72), (231,113,41), (219,40,28),(176, 28, 18), (7,5,16)]
        self.color = self.colorPalette[0]
        self.previousColorStatus = self.color # variable afin de re draw l'aeroport uniquement quand necessaire

        self.routeList = []
        
        self.show = True # si le pays a été acheté, alors on affiche l'aeroport

        self.wasHover = False # afin de savoir si le pays a ete hover pour afficher son nom

        
        self.image:pygame.Surface = pygame.Surface((20, 20), pygame.SRCALPHA)
        self.rect = pygame.Rect(0,0,0,0) # mis a jour dans update
        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 15)



        self.draw()


    def set_remplissage(self, value):
        self.population = value

    def set_unlock(self):
        self.unlock = 1

    def set_lock(self):
        self.unlock = 0

    def set_level(self, value):
        self.level = value

    def getHover(self):
        return self.wasHover
      
    def setHover(self, val):
        self.wasHover=val

    def getRect(self):
        return self.rect

    def setShow(self, val):
        self.show = val

    def getPopulation(self):
        return self.population

    def getId(self):
        return self.id
    
    def getTouristes(self):
        return self.tourists

    def draw(self):
        """"
        affiche les aeroports (symbolisé par un rond)
        """
        pygame.draw.circle(self.image, self.color, (10, 10), 10)

    def addRoute(self, route):
        self.routeList.append(route)

    

    def removeRoute(self,route):
        # a tester
        if route in self.routeList:
            self.routeList.remove(route)

    def updateRoute(self, route):
        pass

    def upgrade(self):
        if self.level < self.levelMax:
            self.level +=1
            
        

    def getRoutes(self):
        return self.routeList
    
    def getLevel(self):
        return self.level
    
    def getLevelMax(self):
        return self.levelMax
    
    def getName(self):
        return self.name
    
    def getCountryName(self):
        return self.country_name

    def getCo(self):
        return self.x, self.y
    
    def getSpecialRoute(self, route):
        # a tester
        if route.end_airport:
            for routeS in self.routeList:
                if (routeS.start_airport == route.start_airport and routeS.end_airport == route.end_airport):
                    return routeS
        return None
    

    def getXMostDestination(self, X):
        copyList = list(self.tourists)
        # j'ai trouvé sur google c'est trop pratique
        # ca signifie que pour chaque element grp de la liste, on trie par rapport a grp.population et les e c'est des touristGroup
        return sorted(copyList, key=lambda grp: grp.population, reverse=True)[:X]
    

    def getProportionRemplissage(self):
        return self.population / self.capacity[self.level]

    def addTouriste(self, touriste):
        self.tourists.append(touriste)
        self.population += touriste.getPopulation()
    

    # on recupere tous les touristes
    def getTouristList(self):
        return self.tourists
    
    def getTouristListByNextConnection(self, conne):
        # ici on retourne tous les touristes mais uniquement ceux avec 
        liste = []
        for tourist in self.tourists:
            if tourist.nextConnection: # si c'est different de None
                if tourist.nextConnection.name == conne.name:
                    liste.append(tourist)
        return liste

    def resetTourist(self):
        self.tourists.clear()
        self.population = 0

    def removeTourist(self, touristList):
        # liste initial : [paris:10, lyon, 5, dijon : 21]
        # liste envoyé : [paris 10, dijon 15] => on enleve 10 a paris et 15 a dijon
        #liste retourné [lyon 5, dijon 6]
        
        #print(f"entrée{[str(tourist) for tourist in self.tourists]}")
        while len(touristList) > 0:
            for i in range(len(self.tourists)):
                if self.tourists[i].getDestination() == touristList[-1].getDestination():
                    self.tourists[i].incrementPopulation(-touristList[-1].getPopulation())
                    if self.tourists[i].getPopulation() <= 0:
                        self.tourists.pop(i)
                    touristList.pop()

                    break

        self.updatePopulationQuantity()
        #print(f"un avion est partie de {self.name} {[str(tourist) for tourist in self.tourists]}")

    def addTouristeWhenPlaneArrives(self, touristList):
        for tourist in touristList:
            if tourist.getDestination().name != self.name:
                self.tourists.append(TouristGroup(tourist.getPopulation(), tourist.getDestination()))
            else: # alors les touristes sont arrivés a destination
                self.airport_manager.increaseNombreTotalDeTouristeArriveADestination(tourist.getPopulation())
                #print("airport, touristes arrivés", tourist.getPopulation())
                


        self.tourists = TouristGestion.removeDuplicateGroups(self.tourists)
        self.update_nextConnection()
        self.updatePopulationQuantity()

        #print(f" un avion est arrivé a {self.name} {[str(tourist) for tourist in self.tourists]}")

    

    def updatePopulationQuantity(self): 
        self.population = 0
        for tourist in self.tourists:
            self.population += tourist.getPopulation()
        
        #print(self.population)

    
    def update_color(self):
        proportion_of_capacity:float = self.population/self.capacity[self.level]
        if proportion_of_capacity >= 0.3 and proportion_of_capacity < 0.55:
            self.color = self.colorPalette[1]
        elif proportion_of_capacity >= 0.55 and proportion_of_capacity < 0.75:
            self.color = self.colorPalette[2]
        elif proportion_of_capacity >= 0.75 and proportion_of_capacity < 0.85:
            self.color = self.colorPalette[3]
        elif proportion_of_capacity >= 0.85 and proportion_of_capacity < 1.0:
            self.color = self.colorPalette[4]
        elif proportion_of_capacity >= 1.0 and proportion_of_capacity < 1.1:
            self.color = self.colorPalette[5]
        elif proportion_of_capacity >= 1.1:
            self.color = self.colorPalette[-1]
        else:
            self.color = self.colorPalette[0]
    
    def update_deltatimeBetweenAddPpl(self):
        self.deltatimeBetweenAddPpl = 2*random.gauss(1, 0.1) #moyenne, ecart type

    def update_addPplCsteFactor(self):
        self.addPplCsteFactor = random.randint(-2, self.level*self.attractivity) # on test des fonctions un peu au hasard, on equilibrera plus tard

    
    def update_time(self):
        self.time += self.screen.get_delta_time()/1000

    def update_population(self):

        if self.time > self.deltatimeBetweenAddPpl: #nombre au hasard autour de 2 sec
            # il faut verifier si il y a plusieurs aeroports, si il n'y en a que un, on genere pas de touriste
            if self.airport_manager.getNumberOfUnloackedAirport() >1:
                self.update_deltatimeBetweenAddPpl()
                self.update_addPplCsteFactor()
                quantity = self.level*3*self.attractivity + self.addPplCsteFactor

                self.population += quantity # on ajoute du monde
                destination = TouristGestion.getRandomAirportDest(self, self.airport_manager) # destination au hasard pour l'instant
                # plus tard, la destination sera pondéré en fonction du nombre d'escale, de la distance, etc (algo a definir)
                # on calcul le chemin que le touriste va empreinter
                

                self.tourists.append(TouristGroup(quantity, destination))
                self.tourists = TouristGestion.removeDuplicateGroups(self.tourists) # on enlève les duplications des grps de touriste



            # C'EST ICI QU'IL FAUT FAIRE LE CALCUL ET PAS AVANT, ON MET A JOUR TOUT LE MONDE EN CAS D'UPDATE DES ROUTES
                self.update_nextConnection()

            self.time = 0

            #if self.name == "Paris" or self.name == "jso":
            #    print(f"{self.name} => {[str(tourist) for tourist in self.tourists]}")
            

    def update_nextConnection(self):
        for touristGrp in self.tourists:
                dest = touristGrp.destination
                touristPath = TouristGestion.shortedPathBtwTwoAirport(self, dest, self.airport_manager)
                nextConnection = None
                if len(touristPath) > 1: 
                    nextConnection = touristPath[1]
                touristGrp.setNextConnection(nextConnection)


    def update(self):
        if self.show :
            self.rect = self.image.get_rect(center=(self.x, self.y))

        else:
            self.rect = pygame.Rect(0,0,0,0)


        if self.show:
            self.update_time()
            self.update_population()
            self.update_color()

            if self.previousColorStatus != self.color:
                self.draw()
        self.previousColorStatus = self.color

        

