import pygame
import random

class Airport(pygame.sprite.Sprite):
    def __init__(self, x, y, screen, name="Airport1"):
        super().__init__()
        self.image:pygame.Surface = pygame.Surface((20, 20), pygame.SRCALPHA)
        
        self.rect = self.image.get_rect(center=(x, y))
        self.name:str = name
        self.level:int = 1
        self.attractivity: float=1
        self.capacity:int=600
        self.population:int = 0
        self.screen = screen

        self.x:int = x
        self.y:int = y

        self.time = 0.0
        self.deltatimeBetweenAddPpl = 2
        self.addPplCsteFactor = 2




        self.routeList = []

        self.draw()

    def draw(self):
        """"
        affiche les aeroports (symbolisé par un rond)
        """
        pygame.draw.circle(self.image, (0, 0, 255), (10, 10), 10)

    def addRoute(self, route):
        self.routeList.append(route)

    def removeRoute(self,route):
        # a tester
        if route in self.routeList:
            self.routeList.remove(route)

    def updateRoute(self, route):
        pass

    def getRoute(self):
        # a tester
        return self.routeList
    
    def getSpecialRoute(self, route):
        # a tester
        if route.end_airport:
            for routeS in self.routeList:
                if (routeS.start_airport == route.start_airport and routeS.end_airport == route.end_airport):
                    return routeS
        return None
    
    def update_deltatimeBetweenAddPpl(self):
        self.deltatimeBetweenAddPpl = 3*random.gauss(1, 0.1) #moyenne, ecart type

    def update_addPplCsteFactor(self):
        self.addPplCsteFactor = random.randint(-2, self.level*self.attractivity) # on test des fonctions un peu au hasard, on equilibrera plus tard

    
    def update_time(self):
        self.time += self.screen.get_delta_time()/1000

    def update_population(self):

        if self.time > self.deltatimeBetweenAddPpl: # toutes les deux secondes
            self.update_deltatimeBetweenAddPpl()
            self.update_addPplCsteFactor()

            self.population += self.level*2*self.attractivity + self.addPplCsteFactor # on ajoute du monde
            self.time = 0
            print(self.name, self.population, self.deltatimeBetweenAddPpl)

    
    def update(self):
        self.update_time()
        self.update_population()

        

