from save import Save
from sql import Sql
from countryManager import CountryManager

class Load:

    @staticmethod
    def LoadData(countryManager, player):
        Load.loadCountry(countryManager, player)

    @staticmethod
    def loadCountry(countryManager, player):
        idUnlock = Sql.recup_data("Countries", "Unlock", 1, "Id")
        idToUnlock = []
        for id in idUnlock:
            idToUnlock.append(id[0])
        countryList = countryManager.getCountries()
        print(idToUnlock)
        for country in countryList:
            if country.get_id() in idToUnlock:
                idToUnlock.remove(country.get_id())
                country.setIsBuy(True) 
                country.set_unlock()
                player.new_country()
