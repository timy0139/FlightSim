from airport import Airport
from greatcircle import GreatCircle
import csv

def get_airport_triplets(csv_filename, width_Map, height_Map):
 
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
                x,y = GreatCircle.spherical_to_cartesian_co_2d(longitude, latitude, width_Map, height_Map)
                airport_list.append((x, y, name))
                
        return airport_list
    
    except FileNotFoundError:
        print(f"Erreur : Le fichier {csv_filename} n'a pas été trouvé")
        return []
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier : {str(e)}")
        return []
    
filename = "../data/large_airports.csv"

def load_airports(group, width_Map, height_Map):
    airports = get_airport_triplets(filename, width_Map, height_Map)
    for airport in airports:
            aeroport = Airport(airport[0], airport[1], airport[2])
            group.add(aeroport)
