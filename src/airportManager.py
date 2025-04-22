class airportManager:
    def __init__(self):
        self.airports = []
        self.routes = []

    def getAirports(self):
        return self.airports
    
    def getRoutes(self):
        return self.routes
    
    def addAirport(self, airport):
        self.airports.append(airport)

    def addRoute(self, route):
        self.airports.append(route)