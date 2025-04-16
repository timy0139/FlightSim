import pygame

class Airport(pygame.sprite.Sprite):
    def __init__(self, x, y, name="Airport1"):
        super().__init__()
        self.image:pygame.Surface = pygame.Surface((20, 20), pygame.SRCALPHA)
        
        self.rect = self.image.get_rect(center=(x, y))
        self.name:str = name

        self.x:int = x
        self.y:int = y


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