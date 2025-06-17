from sql import Sql
from airport import Airport
from country import Country
from airportManager import AirportManager
from countryManager import CountryManager
class Save:
    
    @staticmethod
    def Save_all():
        Save.save_airports()


    def save_airports():
        for airpo in AirportManager.getAirports():
            if airpo.unlock == 1:
                Sql.unlock_airport(airpo.id)
                Sql.update_table("Airports", "Level", airpo.level, airpo.id)
                Sql.update_table("Airports", "Remplissage", airpo.getPopulation, airpo.id)

    def save_countries():
        for count in CountryManager.getCountries():
            Sql.unlock_countries(count.id)