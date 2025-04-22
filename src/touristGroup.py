class TouristGroup:
    def __init__(self, population, destination):
        self.destination = destination
        self.population = population


    def getDestination(self):
        return self.destination
    
    def getPopulation(self):
        return self.population
    
    def setDestination(self, newDest):
        self.destination = newDest
    
    def setPopulation(self, newPop):
        self.population = newPop
    
    def incrementPopulation(self, incr=1):
        self.population += incr