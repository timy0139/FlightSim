import random
from dijkstra import dijkstra

class TouristGestion:
    """Class ne contenant que des static method
    Cette Class contiendra toutes les method necessaire a la gestion des tourist,
    par exemple, le choix de la destination d'un voyageur, le calcul de combien il va rapport etc
    La class sera coupler avec une deuxieme class plus tard Airport gestion qui contiendra la totalité
    des aeroports et des routes ainsi qu'un algo pour calculer le chemin"""
    @staticmethod
    def getRandomAirportDest(airportOrigin, airport_manager):
        
        airportDestList = airport_manager.getUnloackedAirports()

        if not airportDestList or len(airportDestList) <= 1:
            #print("TouristGestion -> pas d'aeroport")
            return None # si pas de airport manager ou un seul aeroport sur la carte -> soucis
        
        airport = airportOrigin
        while airport.name==airportOrigin.name:#tant qu'on a le meme
            #on choisi un aeroport random dans la liste
            airport = random.choice(airportDestList)
        
        return airport

    #il faut ponderer les destination avec un algo

    @staticmethod
    def removeDuplicateGroups(groups):
        #entree : ['Paris : 3', 'Brest : 2', 'jso : 1', 'jso : 4', 'jso : 4']
        #sortie : ['Paris : 3', 'Brest : 2', 'jso : 9']

        liste={} # {dest1 : objAvecCetteDest, dest2:objAvecCetteDest, dest3:objAvecCetteDest} # faire comme ca,
        #ca eviter un for:for donc on passe de o(n²) à o(n)
        for group in groups:
            dest = group.getDestination()
            if dest in liste:
                liste[dest].incrementPopulation(group.getPopulation())
            else:
                liste[dest] = group


        return list(liste.values())
    
    @staticmethod
    def shortedPathBtwTwoAirport(initAirport, finalAirport, airport_manager):
        
        if not initAirport or not finalAirport:
            return []
        
        # verifier si initAiport = finalAirport ici ou directeme,nt dans dijkstza
        if initAirport.name == finalAirport.name :
            return []

        # verifier si le chemin à deja été calculé :
        if (initAirport.name, finalAirport.name) in airport_manager.pathList.keys():
            path = airport_manager.pathList[(initAirport.name, finalAirport.name)]

        elif (finalAirport.name, initAirport.name) in airport_manager.pathList.keys():
            path = airport_manager.pathList[(finalAirport.name, initAirport.name)][::-1]

        #verifier si l'un des deux n'a pas de route ici ou directement dans dijkstra (ou A* plus tard)
        elif len(initAirport.getRoutes()) == 0:
            return []
        
        elif len(finalAirport.getRoutes()) == 0:
            return []

        else:
            path = dijkstra(initAirport, finalAirport, airport_manager)
            airport_manager.saveAllPathFromPath(path)
        
        if len(path)>1:
            return path
        return [] # pas de chemin possible
