class AirportManager:
    """cette class a pour objectif de generer les aeroports dans le globalité
    ici seront regroupé tous les aeroports et routes existantes et dans cette class seront present des static method utilise pour le tourisme
    Par exemple, trouver le chemin entre 2 aeroports"""
    def __init__(self):
        self.airports = []
        self.routes = []
        self.matrice = []

    def getAirports(self):
        return self.airports
    
    def getRoutes(self):
        return self.routes
    
    def addAirport(self, airport):
        self.airports.append(airport)

    def addRoute(self, route):
        self.airports.append(route)