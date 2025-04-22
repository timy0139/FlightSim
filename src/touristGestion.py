import random


class TouristGestion:
    """Class ne contenant que des static method
    Cette Class contiendra toutes les method necessaire a la gestion des tourist,
    par exemple, le choix de la destination d'un voyageur, le calcul de combien il va rapport etc
    La class sera coupler avec une deuxieme class plus tard Airport gestion qui contiendra la totalité
    des aeroports et des routes ainsi qu'un algo pour calculer le chemin"""
    @staticmethod
    def getRandomAirportDest(airportOrigin, airport_manager):
        
        airportDestList = airport_manager.getAirports()

        if not airportDestList or len(airportDestList) <= 1:
            return None # si pas de airport manager ou un seul aeroport sur la carte -> soucis
        
        airport = airportOrigin
        while airport.name==airportOrigin.name:#tant qu'on a le meme
            #on choisi un aeroport random dans la liste
            airport = random.choice(airportDestList)
        
        return airport

    #il faut ponderer avec un algo
