from sql import Sql
import os
class Save:
    
    @staticmethod
    def Save_all(airportManager, countryManager, player, activePlayer):
        print("Sauvegarde en cours...")
        Save.reset_Save(activePlayer)
        Save.save_airports(airportManager, activePlayer)
        Save.save_countries(countryManager, activePlayer)
        Save.save_route(airportManager, activePlayer)
        Save.save_planes(airportManager, activePlayer)
        Save.save_touristes(airportManager, activePlayer)
        Save.save_dataPlayer(player, airportManager,activePlayer)

        player.game.map.screen_capture(f"../capture/save/map_photo-{activePlayer}.png")

        print("Sauvegarde Terminé")

    @staticmethod
    def save_airports(airportManager, activePlayer):
        for airpo in airportManager.getAirports():
            if airpo.unlock == 1:
                Sql.unlock_airport(airpo.id, activePlayer)
                Sql.update_table("Airports", "Level", airpo.getLevel(), airpo.getId(), activePlayer)
                Sql.update_table("Airports", "Remplissage", airpo.getPopulation(), airpo.getId(), activePlayer)

    @staticmethod
    def save_countries(countryManager, activePlayer):
        for count in countryManager.getCountries():
            if count.get_unlock() == 1:
                Sql.unlock_countries(count.id, activePlayer)

    @staticmethod
    def save_route(airportManager, activePlayer):
        Sql.resetRoad(activePlayer)
        for road in airportManager.getRoutes():
            Sql.unlock_route(road, activePlayer)


    @staticmethod
    def save_planes(airportManager, activePlayer):
        Sql.resetPlane(activePlayer)
        for route in airportManager.getRoutes():
            for plan in route.getPlanes():
                Sql.unlock_plane(route, plan, activePlayer)
        


    @staticmethod
    def save_touristes(airportManager, activePlayer):
        Sql.resetTouristes(activePlayer)
        data = []
        for airp in airportManager.getAirports():
            for tour in airp.getTouristes():
                touriste = (None, airp.getId(), tour.getDestination().getId(), tour.getPopulation(), activePlayer)
                data.append(touriste)
        

        for route in airportManager.getRoutes():
            for plan in route.getPlanes():
                for tour in plan.getTouristes():
                    touriste = (plan.getId(), None, tour.getDestination().getId(), tour.getPopulation(), activePlayer)
                    data.append(touriste)
        Sql.newtouriste(data)

    @staticmethod
    def save_dataPlayer(player,airportManager, activePlayer):
        Sql.save_dataplayer(player,airportManager, activePlayer)


    @staticmethod
    def reset_Save(activePlayer):
        print("donnée supprimer")
        #Airports
        Sql.resetAirports(activePlayer)
        #countries
        Sql.resetCountries(activePlayer)
        #Roads
        Sql.resetRoad(activePlayer)
        #Tourists
        Sql.resetTouristes(activePlayer)
        #planes
        Sql.resetPlane(activePlayer)
        #player
        Sql.resetPlayerData(activePlayer)
        
        file_capture_save_name = "../capture/save/map_photo-"+str(activePlayer)+".png"
        if os.path.exists(file_capture_save_name):
            os.remove(file_capture_save_name)
        


