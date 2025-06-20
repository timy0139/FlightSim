from sql import Sql

class Save:
    
    @staticmethod
    def Save_all(airportManager, countryManager, player):
        print("Sauvegarde en cours...")
        Save.reset_Save()
        Save.save_airports(airportManager)
        Save.save_countries(countryManager)
        Save.save_route(airportManager)
        Save.save_planes(airportManager)
        Save.save_touristes(airportManager)
        Save.save_dataPlayer(player, airportManager)
        print("Sauvegarde Terminé")

    @staticmethod
    def save_airports(airportManager):
        for airpo in airportManager.getAirports():
            if airpo.unlock == 1:
                Sql.unlock_airport(airpo.id)
                Sql.update_table("Airports", "Level", airpo.getLevel(), airpo.id)
                Sql.update_table("Airports", "Remplissage", airpo.getPopulation(), airpo.id)

    @staticmethod
    def save_countries(countryManager):
        for count in countryManager.getCountries():
            if count.get_unlock() == 1:
                Sql.unlock_countries(count.id)

    @staticmethod
    def save_route(airportManager):
        Sql.resetRoad()
        for road in airportManager.getRoutes():
            Sql.unlock_route(road)


    @staticmethod
    def save_planes(airportManager):
        Sql.resetPlane()
        n=0
        for route in airportManager.getRoutes():
            for plan in route.getPlanes():
                n+=1
        for route in airportManager.getRoutes():
            for plan in route.getPlanes():
                Sql.unlock_plane(route, plan)
        


    @staticmethod
    def save_touristes(airportManager):
        data = []
        for airp in airportManager.getAirports():
            for tour in airp.getTouristes():
                touriste = (None, airp.getId(), tour.getDestination().getId(), tour.getPopulation())
                data.append(touriste)
        

        for route in airportManager.getRoutes():
            for plan in route.getPlanes():
                for tour in plan.getTouristes():
                    touriste = (plan.getId(), None, tour.getDestination().getId(), tour.getPopulation())
                    data.append(touriste)
        Sql.newtouriste(data)

    @staticmethod
    def save_dataPlayer(player,airportManager):
        Sql.save_dataplayer(player,airportManager)


    @staticmethod
    def reset_Save():
        print("donnée supprimer")
        #Airports
        Sql.resetAirports()
        #countries
        Sql.resetCountries()
        #Roads
        Sql.resetRoad()
        #Tourists
        Sql.resetTouristes()
        #planes
        Sql.resetPlane()
        #player
        Sql.resetPlayerData()


