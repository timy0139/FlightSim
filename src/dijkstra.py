import heapq

def dijkstra(initAirport, finalAirport, airport_manager):

    #print(f"debut :{initAirport.name}, fin :{finalAirport.name}")
    #explication dijkstra yvan monka
    #https://youtu.be/rHylCtXtdNs?si=Kand6OFDSdMC7rs_
    if initAirport == finalAirport: return []

    # pour cette algorithme, il faudrait utiliser des files de priorité, c'est un peu comme des files mais les elements ont des priorité, 
    # on enfile classiquement mais quand on defile, ca recup le truc le plus prioritaire, c'est coherent avec le principe du tableau dans 
    # la video du yvan monka quand il choisi dans la ligne la lettre (le noeud) avec la distance la plus basse
    # module pour utiliser ca : heapq
    # c'est beaucoup trop dur sjdhlfshflkjdq ca casse la tête
    # update : un jour plus tard, ca fonctionne toujours pas kjkhdj
    # ca fonctionnait pas a cause d'une erreur d'indentation...

    #permet de stocker la distance minimum vers chaque aeroport
    distances = {aeroport: float('inf') for aeroport in airport_manager.getUnloackedAirports()}
    distances[initAirport] = 0

    #memorise l'aeroport precedant dans le chemin le plus court vers chaque aeroport
    predecesseurs = {aeroport: None for aeroport in airport_manager.getUnloackedAirports()} # la ligne d'avant

    visites = [] # les aeroports qu'on a deja visité
    
    # File de priorité : (distance, aeroport)
    file_priorite = [(0, initAirport)]

    aeroport_vers_indice = {aeroport: i for i, aeroport in enumerate(airport_manager.getUnloackedAirports())}


    while file_priorite:
        distance_actuelle, aeroport_actuel = heapq.heappop(file_priorite)

        if aeroport_actuel == finalAirport:
            break

        if aeroport_actuel in visites:
            continue

        visites.append(aeroport_actuel)

        indice_actuel = aeroport_vers_indice[aeroport_actuel] # indice de l'aeroport

        for indice_voisin in range(len(airport_manager.getUnloackedAirports())): # on regarde chaque indice de la ligne pour trouver les voisins
            # distance entre l'aeroport actuel et le voisin dans la matrice
            distance = airport_manager.matriceRoutes[indice_actuel][indice_voisin]

            if distance != float('inf'): # on verifiei que la route existe bien et donc que ce soit un voisin
                
                voisin = airport_manager.getUnloackedAirports()[indice_voisin]

                if voisin not in visites: # si on a jamais visité 
                    #on calculul la distance totale pour atteindre le voisin via l'aéroport actuel
                    nouvelle_distance = distance_actuelle + distance

                    if nouvelle_distance < distances[voisin]: # si c'est plus petit, comme dans la video, ca veut dire qu'on a trouver un chemin plus court pour y aller donc on choisi lui
                        distances[voisin] = nouvelle_distance
                        predecesseurs[voisin] = aeroport_actuel

                        heapq.heappush(file_priorite, (nouvelle_distance, voisin))
                        # et on ajoute a la file de priorite pour traité le chemin le plus court dans l'étape d'apres, 
                        #correspond au passage a la ligne suivant dans la video

    if predecesseurs[finalAirport] is None and initAirport != finalAirport:
        return []
    
    cheminFinal = []
    tempAirport = finalAirport

    while tempAirport is not None:
        cheminFinal.insert(0, tempAirport) # on insert au debut de la liste pour eviter de devoir inverse la liste apres
        tempAirport = predecesseurs[tempAirport] 
        # au debut j'avais mis .append() mais du coup, au return final, on aurait du retourner cheminFinal[::-1]


    #print(f"debut :{initAirport.name}, fin :{finalAirport.name} => chemin : , {[etape.name for etape in cheminFinal]}")
    return cheminFinal


        
