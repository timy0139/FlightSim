from sql import Sql
from airport import Airport
from country import Country
from airportManager import AirportManager
from countryManager import CountryManager
class Save:
    
    @staticmethod
    def Save_all(airportManager, countryManager):
        print("Sauvegarde en cours...")
        Save.save_airports(airportManager)
        Save.save_countries(countryManager)
        Save.save_route(airportManager)
        print("Sauvegarde Terminé")

    @staticmethod
    def save_airports(airportManager):
        for airpo in airportManager.getAirports():
            if airpo.unlock == 1:
                Sql.unlock_airport(airpo.id)
                Sql.update_table("Airports", "Level", airpo.level, airpo.id)
                Sql.update_table("Airports", "Remplissage", airpo.getPopulation(), airpo.id)

    @staticmethod
    def save_countries(countryManager):
        for count in countryManager.getCountries():
            Sql.unlock_countries(count.id)

    @staticmethod
    def save_route(airportManager):
        Sql.resetRoad()
        for road in airportManager.routes:
            Sql.unlock_route(road.getDeparture(), road.getArrival())

    @staticmethod
    def reset_Save():
        #Airports
        Sql.resetAirports()
        #countries
        Sql.resetCountries()
        #Roads
        Sql.resetRoad()