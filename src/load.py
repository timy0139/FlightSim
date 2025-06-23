from sql import Sql
from flightroute import FlightRoute
from plane import Plane
from touristGroup import TouristGroup


class Load:

    @staticmethod
    def LoadData(countryManager, player, airportsManager, map, screen, activePlayer):
        """Cette fonction s'occupe de charger une sauvegarde et de l'implémenter dans le jeu
        
        Paramètre:
            countryManager : Objet de CoutryManager
            player : Objet de Player
            airportManager : Objet de AirportManager
            map : Objet de Map
            screen : Objet de Screen: activePlayer
            activePlayer : int -> Numéro de la sauvegarde active"""
        
        for airport in airportsManager.getAirports():
            airport.resetTourist()
            airport.set_lock()
            airport.setShow(False)

        for route in airportsManager.getRoutes():

            for plane in route.getPlanes():
                map.group.remove(plane)
            route.resetPlane()
            map.group.remove(route)

        for country in countryManager.getCountries():
            country.setIsBuy(False)
            country.set_lock()
            country.update()
        player.setPaysUnlock(0)

        airportsManager.resetRoutes()
        airportsManager.resetAirports()
        countryManager.resetCountries()


        Load.loadCountry(countryManager, player, activePlayer)
        Load.loadAirports(airportsManager, activePlayer)
        Load.loadRoutes(airportsManager, map, activePlayer)
        Load.loadPlanes(airportsManager, map, player, screen, activePlayer)
        Load.LoadTourists(airportsManager, activePlayer)   
        Load.loadDataPlayer(player, airportsManager, activePlayer)
            

    @staticmethod
    def loadCountry(countryManager, player, activePlayer):
        """Cette fonction s'occupe de charger les pays depuis une sauvegarde et de l'implémenter dans le jeu
        
        Paramètre:
            countryManager : Objet de CoutryManager
            player : Objet de Player
            activePlayer : int -> Numéro de la sauvegarde active"""
        idUnlock = Sql.recup_countries(activePlayer)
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
    def loadAirports(airportsManager, activePlayer):
        """Cette fonction s'occupe de charger les aéroports depuis une sauvegarde et de l'implémenter dans le jeu
        
        Paramètre:
            airportManager : Objet de AirportManager
            activePlayer : int -> Numéro de la sauvegarde active"""
        data = Sql.recup_airports(activePlayer)
        airportList = airportsManager.getAirports()
        for air_load in data:
            if air_load[5] == 1:
                for airport in airportList:
                    if airport.getId() == air_load[0]:
                        airport.set_unlock()
                        airport.set_level(air_load[3])
                        airport.setShow(True)
                        airportsManager.addUnloackedAirports(airport)

    @staticmethod
    def loadRoutes(airportsManager, map, activePlayer):
        """Cette fonction s'occupe de charger les routes depuis une sauvegarde et de l'implémenter dans le jeu
        
        Paramètre:
            airportManager : Objet de AirportManager
            map : Objet de Map
            activePlayer : int -> Numéro de la sauvegarde active"""
        
        data = Sql.recup_routes(activePlayer)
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
    def loadPlanes(airportsManager, map, player, screen, activePlayer):
        """Cette fonction s'occupe de charger les avions depuis une sauvegarde et de l'implémenter dans le jeu
        
        Paramètre:
            player : Objet de Player
            airportManager : Objet de AirportManager
            map : Objet de Map
            screen : Objet de Screen: activePlayer
            activePlayer : int -> Numéro de la sauvegarde active"""
        
        data = Sql.recupPlanes(activePlayer)
        for avion in data:
            for route in airportsManager.getRoutes():
                if route.getId() == avion[2]:
                    
                    plane = Plane(avion[0],route, dir= avion[3], nbTourist=avion[4], level=avion[5], player=player, screen=screen)
                    map.group.add(plane, layer=4)
        
    @staticmethod
    def LoadTourists(airportsManager, activePlayer):
        """Cette fonction s'occupe de charger les touristes depuis une sauvegarde et de l'implémenter dans le jeu
        
        Paramètre:
            airportManager : Objet de AirportManager
            activePlayer : int -> Numéro de la sauvegarde active"""
        
        data = Sql.recupTourists(activePlayer)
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
            

            #print("destination", dest)
            tour = TouristGroup(tourist[4], dest)
            lieu.addTouriste(tour)   

    @staticmethod
    def loadDataPlayer(player, airportManager, activePlayer):
        """Cette fonction s'occupe de charger les données du joueur depuis une sauvegarde et de l'implémenter dans le jeu
        
        Paramètre:
            player : Objet de Player
            airportManager : Objet de AirportManager
            activePlayer : int -> Numéro de la sauvegarde active"""
        
        data = Sql.recup_dataPlayer(activePlayer)
        player.set_coin(data[0][1])
        player.set_gemme(data[0][2])
        player.setTemps_de_jeu(data[0][3])
        player.setTotalGain(data[0][4])
        player.setTotalDepense(data[0][5])
        airportManager.setNombreTotalDeTouristeArriveADestination(data[0][6])
        player.setPaysUnlock(data[0][7])


