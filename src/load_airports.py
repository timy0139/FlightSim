from airport import Airport
from greatcircle import GreatCircle
from airportName import AirportName
from sql import Sql


def get_airport_triplets(activePlayer):
    """Cette fonction s'occupe de récupérer les données des aéroports depuis la base de donnée pour les traiter afin
      de créer les objets airports 
      Paramètre:
            activePlayer : int -> numéro de la sauvegarde active (1,2,3)
            
    Return:
            airport_list: list de int/float/str"""
    

    airports = Sql.recup_airports(activePlayer)
    countries = Sql.recup_all_countries(activePlayer)
    countriesLink = {}
    for country in countries:
        countriesLink[country[0]] = country[2]
        

    airport_list = []

    for airport in airports:
        id = airport[0]
        name = airport[2]
        latitude = float(airport[8])  # Convertir en float
        longitude = float(airport[7])  # Convertir en float  
        attractivity = airport[9]
        x,y = GreatCircle.spherical_to_cartesian_co_2d(longitude, latitude)
        country_name = countriesLink[airport[6]]
        airport_list.append((id,x, y, name, country_name, attractivity))
            
    return airport_list
    

def load_airports(screen, group, airportManager, map, activePlayer):
    """Cette fonction charge les aéroports, crée les objets et les affiches sur la map
    
    Paramètre:
            screen : Objet de Screen
            group : group d'objet affiher sur la carte
            airportManager : Objet de AirportManager
            map : Objet de Map
            activePlayer : int -> numéro de la sauvegarde active"""
    
    
    airports = get_airport_triplets(activePlayer)

    for airport in airports:
                            # id         x             y      screen   name        country_name
        #print(airport)
        #if airport[3] != "Keflavik": # finalement, ca faisait tout bugger
        aeroport = Airport(airport[0],airport[1], airport[2], screen, airport[3], airport[4], airportManager, attractivity=airport[5])
        airportName = AirportName(screen=screen, map=map ,airport=aeroport, isShow=True) # affichage du nom de l'aeroport

        group.add(aeroport, layer=3)
        group.add(airportName)
    
        airportManager.addAirport(aeroport)
