from airport import Airport
from greatcircle import GreatCircle

from airportName import AirportName
from sql import Sql


def get_airport_triplets():
    airports = Sql.recup_airports()
    countries = Sql.recup_countries()
    countriesLink = {}
    for country in countries:
        countriesLink[country[0]] = country[1]
        

    airport_list = []
    

    for airport in airports:
        id = airport[0]
        name = airport[1]
        latitude = float(airport[7])  # Convertir en float
        longitude = float(airport[6])  # Convertir en float  
        x,y = GreatCircle.spherical_to_cartesian_co_2d(longitude, latitude)
        country_name = countriesLink[airport[5]]
        airport_list.append((id,x, y, name, country_name))
            
    return airport_list
    

    



def load_airports(screen, group, airportManager, map):
    airports = get_airport_triplets()

    for airport in airports:
                            # id         x             y      screen   name        country_name
        #print(airport)

        aeroport = Airport(airport[0],airport[1], airport[2], screen, airport[3], airport[4], airportManager)
        airportName = AirportName(screen=screen, map=map ,airport=aeroport, isShow=True) # affichage du nom de l'aeroport


        group.add(aeroport, layer=3)
        group.add(airportName)

        airportManager.addAirport(aeroport)
