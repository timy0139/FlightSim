class TouristGroup:
    def __init__(self, population, destination, nextConnection=None):
        self.destination = destination #type aiport
        self.nextConnection = nextConnection
        self.population = population


    def getDestination(self):
        return self.destination
    
    def getPopulation(self):
        return self.population
    
    def getNextConnection(self):
        return self.nextConnection
    
    def setDestination(self, newDest):
        self.destination = newDest

    def setNextConnection(self, nextConne):
        self.nextConnection = nextConne
    
    def setPopulation(self, newPop):
        self.population = newPop
    
    def incrementPopulation(self, incr=1):
        self.population += incr
        
    def __str__(self):
        connectionName = None
        if self.nextConnection:
            connectionName = self.nextConnection.name
        return f"{self.destination.name} : {self.population} (next dest : {connectionName})"