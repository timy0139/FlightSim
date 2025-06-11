from airport import Airport
from greatcircle import GreatCircle
import csv
from airportName import AirportName
def get_airport_triplets(csv_filename):
 
    airport_list = []
    
    try:
        with open(csv_filename, 'r', encoding='utf-8') as file:
            # Créer un lecteur CSV avec le délimiteur ';'
            csv_reader = csv.reader(file, delimiter=';')
            
            # Passer la première ligne (en-tête)
            next(csv_reader)
            
            # Pour chaque ligne, créer un triplet et l'ajouter à la liste
            for row in csv_reader:
                name = row[0]
                latitude = float(row[1])  # Convertir en float
                longitude = float(row[2])  # Convertir en float  
                x,y = GreatCircle.spherical_to_cartesian_co_2d(longitude, latitude)
                country_name = row[3]
                airport_list.append((x, y, name, country_name))
                
        return airport_list
    
    except FileNotFoundError:
        print(f"Erreur : Le fichier {csv_filename} n'a pas été trouvé")
        return []
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier : {str(e)}")
        return []
    
filename = "../data/large_airports.csv"

def load_airports(screen, group, airportManager, map):
    airports = get_airport_triplets(filename)
    for airport in airports:
                            # x             y      screen   name        country_name
        #print(airport)
        aeroport = Airport(airport[0], airport[1], screen, airport[2], airport[3], airportManager)
        airportName = AirportName(screen=screen, map=map ,airport=aeroport, isShow=True) # affichage du nom de l'aeroport

        group.add(aeroport, layer=3)
        group.add(airportName)

        airportManager.addAirport(aeroport)
