from country import Country


class CountryManager:

    def __init__(self):
        self.countries:list[Country] = []


    def getCountries(self):
        return self.countries
    
    def addCountry(self, country):
        self.countries.append(country)

    def resetCountries(self):

        for country in self.countries:
            country.setIndexAirport(0)
            country.setIsBuy(False)
            country.resetRect()

            country.set_lock()