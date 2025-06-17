from save import Save
from sql import Sql
from countryManager import CountryManager
from flightroute import FlightRoute
from plane import Plane

class Load:

    @staticmethod
    def LoadData(countryManager, player, airportsManager, map, screen):
        Load.loadCountry(countryManager, player)
        Load.loadAirports(airportsManager)
        Load.loadRoutes(airportsManager, map)
        Load.loadPlanes(airportsManager, map, player, screen)
        Load.LoadTourists()

    @staticmethod
    def loadCountry(countryManager, player):
        idUnlock = Sql.recup_data("Countries", "Unlock", 1, "Id")
        idToUnlock = []
        for id in idUnlock:
            idToUnlock.append(id[0])
        countryList = countryManager.getCountries()
        for country in countryList:
            if country.get_id() in idToUnlock:
                idToUnlock.remove(country.get_id())
                country.setIsBuy(True) 
                country.set_unlock()
                player.new_country()
    
    @staticmethod
    def loadAirports(airportsManager):
        idUnlock = Sql.recup_data("Airports", "Unlock", 1, "Id")
        idToUnlock = []
        for id in idUnlock:
            idToUnlock.append(id[0])
        airportList = airportsManager.getAirports()
        for airport in airportList:
            if airport.getId() in idToUnlock:
                airport.set_unlock()
                airport.setShow(True)
                airportsManager.addUnloackedAirports(airport)

    @staticmethod
    def loadRoutes(airportsManager, map):
        data = Sql.recup_routes()
        for route in data:   
            for airport in airportsManager.getAirports():
                if airport.getId() == route[0]:
                    depart = airport
                elif airport.getId() == route[1]:
                    arrivee = airport
            route = FlightRoute(id = route[2], start_airport=depart, end_airport=arrivee,end_point=None, is_temp=False)
            map.group.add(route, layer = 2)
            #airportsManager.addRoute(route)


    @staticmethod
    def loadPlanes(airportsManager, map, player, screen):
        data = Sql.recupPlanes()
        for avion in data:
            for route in airportsManager.getRoutes():
                if route.getId() == avion[1]:
                    plane = Plane(avion[0],route, dir= avion[2], nbTourist=avion[3], level=avion[4], player=player, screen=screen)
                    map.group.add(plane, layer=4)
                    route.addPlane(plane)
        
    @staticmethod
    def LoadTourists():
        data = Sql.recupTourists()
        print(data)
