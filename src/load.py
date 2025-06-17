from save import Save
from sql import Sql
from countryManager import CountryManager

class Load:

    @staticmethod
    def LoadData(countryManager, player, airportsManager):
        Load.loadCountry(countryManager, player)
        Load.loadAirports(airportsManager)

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