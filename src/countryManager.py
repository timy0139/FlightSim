from country import Country



class CountryManager:

    def __init__(self):
        self.countries = []


    def getCountries(self):
        return self.countries
    
    def addCountry(self, country):
        self.countries.append(country)

    def resetCountries(self):
        self.countries = []