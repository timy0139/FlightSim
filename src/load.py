from sql import Sql
from flightroute import FlightRoute
from plane import Plane
from touristGroup import TouristGroup


class Load:

    @staticmethod
    def LoadData(countryManager, player, airportsManager, map, screen):
        
        for airport in airportsManager.getAirports():
            airport.resetTourist()

        for route in airportsManager.getRoutes():

            for plane in route.getPlanes():
                map.group.remove(plane)
            route.resetPlane()
            map.group.remove(route)

        airportsManager.resetRoutes()

        Load.loadCountry(countryManager, player)
        Load.loadAirports(airportsManager)
        Load.loadRoutes(airportsManager, map)
        Load.loadPlanes(airportsManager, map, player, screen)
        Load.LoadTourists(airportsManager)   
        Load.loadDataPlayer(player, airportsManager)
            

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
        data = Sql.recup_airports()
        airportList = airportsManager.getAirports()
        for air_load in data:
            if air_load[4] == 1:
                for airport in airportList:
                    if airport.getId() == air_load[0]:
                        airport.set_unlock()
                        airport.set_level(air_load[2])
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
            airportsManager.addRoute(route)


    @staticmethod
    def loadPlanes(airportsManager, map, player, screen):
        data = Sql.recupPlanes()
        for avion in data:
            for route in airportsManager.getRoutes():
                if route.getId() == avion[1]:
                    plane = Plane(avion[0],route, dir= avion[2], nbTourist=avion[3], level=avion[4], player=player, screen=screen)
                    map.group.add(plane, layer=4)
        
    @staticmethod
    def LoadTourists(airportsManager):
        data = Sql.recupTourists()
        lieu = None
        for tourist in data:
            if tourist[2] != None:
                for airport in airportsManager.getAirports():
                    if airport.getId() == tourist[3]:
                        dest = airport
                    if airport.getId() == tourist[2]:
                        lieu = airport
                
                
            
            elif tourist[1] != None:
                for airport in airportsManager.getAirports():
                    if airport.getId() == tourist[3]:
                        dest = airport
                for route in airportsManager.getRoutes():
                    for plane in route.getPlanes():
                        if plane.getId() == tourist[0]:
                            lieu = plane
            
            tour = TouristGroup(tourist[4], dest)
            lieu.addTouriste(tour)   

    @staticmethod
    def loadDataPlayer(player, airportManager):
        data = Sql.recup_dataPlayer()
        player.set_coin(data[0][1])
        player.set_gemme(data[0][2])
        player.setTemps_de_jeu(data[0][3])
        player.setTotalGain(data[0][4])
        player.setTotalDepense(data[0][5])
        airportManager.setNombreTotalDeTouristeArriveADestination(data[0][6])
        player.setPaysUnlock(data[0][7])


