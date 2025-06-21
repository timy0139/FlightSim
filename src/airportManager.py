from greatcircle import GreatCircle
import utils

class AirportManager:
    """cette class a pour objectif de generer les aeroports dans le globalité
    ici seront regroupé tous les aeroports et routes existantes et dans cette class seront present des static method utilise pour le tourisme
    Par exemple, trouver le chemin entre 2 aeroports"""
    def __init__(self):
        self.airports = [] #paris, Lyon, dijon # absolument tous les aeroports
        self.unloackedAirports = [] # la liste de tous les aeroports où le pays a été debloqué

        self.matriceDistance = [] # distance entre les aeroports ##à faire##
        """     Paris   Lyon   Dijon
               ______________________
        Paris  |      |      |      |
        Lyon   |      |      |      |
        Dijon  |______|______|______| 
        """
        self.routes = []
        self.matriceRoutes= []

        # chemin deja calculé :
        self.pathList = {} # {(init, final): [aero1, aero2, ...], (init2, final2): [aero3, aero4, ...]} 
        # pour optimiser la memoire, on enregistrera que les chemins une fois, c'est dire : si on a 
        # paris newyork et newyork paris, 
        # on n'enregistrera que paris newyork et si on a besoin de newyork paris, on retournera la jamais paris newyork[::-1]

        self.nombreTotalDeTouristeArriveADestination = 0


    def getNombreTotalDeTouristeArriveADestination(self):
        return self.nombreTotalDeTouristeArriveADestination
    
    def setNombreTotalDeTouristeArriveADestination(self, val):
        self.nombreTotalDeTouristeArriveADestination = val

    def increaseNombreTotalDeTouristeArriveADestination(self, val):
        self.nombreTotalDeTouristeArriveADestination += val
        
    def resetRoutes(self):
        self.routes = []
        
    def resetAirports(self):
        self.matriceRoutes= []
        self.matriceDistance = []
        self.unloackedAirports=[]
        
    def getRoutes(self):
        return self.routes
    
    def getAirports(self):
        return self.airports
    
    def getUnloackedAirports(self):
        return self.unloackedAirports
    
    def getNumberOfUnloackedAirport(self):
        return len(self.unloackedAirports)
    
    def getRoutes(self):
        return self.routes
    
    def getNumberOfCreatedRoutes(self):
        return len(self.routes)
    
    def addAirport(self, airport):
        self.airports.append(airport)

    def addUnloackedAirports(self, airport):
        self.unloackedAirports.append(airport)
        self.updateDistanceMatrice(airport)
        self.updateMatriceRoute()


    def addRoute(self, route):
        if route not in self.routes:

            self.routes.append(route) #petite erreur d'inattention, avant c'etait self.airport
            route.start_airport.addRoute(route)
            route.end_airport.addRoute(route)
            # on remet les chemin deja calculé à 0 car on a mis a jour les routes
            self.pathList = {}
            self.updateMatriceRoute(route)
            # on ajoute les routes dans les airports individuel aussi :
            
        
        


    def updateDistanceMatrice(self, airport):
        """initial
               Paris   Lyon   
               _________________
        Paris  |   0   |  200  | 
        Lyon   |  200  |   0   |   
        """
        """final
                 Paris   Lyon         Dijon
               _______________________________
        Paris  |    0     |  200   |   50    |
        Lyon   |   200    |   0    |   25    |
        Dijon  |____50____|___25___|____0____| 
        """
        #observation : matrice symetrique (permet une optimisation en o(n) au lieu de o(n²) avec Mi=j = 0
        #matrice carré passe de o(n) au lieu de o(2n), legere optimisation
        if len(self.matriceDistance) == 0:
            self.matriceDistance.append([0]) # si il y a pas d'aeroport avant, ca veut dire qu'on ajoute le premier aeroport et la distance entre cet aeroport et lui meme est de 0
        else:
            self.matriceDistance.append([-1]*len(self.matriceDistance))

            for i in range(len(self.matriceDistance)):
                
                final_airport = self.unloackedAirports[i]

                if final_airport == airport:
                    distance = 0
                else: 
                    distance = GreatCircle.great_circle_distance_cart_co_init(airport.x, airport.y, final_airport.x, final_airport.y)

                if i != len(self.matriceDistance): # evite le conflit quand i = au dernier index [-1]
                    self.matriceDistance[i].append(distance)#la distance

                self.matriceDistance[-1][i]=distance #le ieme indice de la derniere ligne, est egal au dernier indice de la ligne i car matrice carré et symetrique
        #print(self.airports[-1].name)
        #print(self.matriceDistance)


    #
    ############# A OPTIMISER #############
    # -> A CHAQUE FOIS ON RECREER TOUTES LA MATRICE, 
    # ON PEUT OPTIMISER EN GARDANT LES DATAS QU'ON CONNAIT D'AVANT MAIS 
    # CA AJOUTE UNE DIFFICULTE CAR LE NOMBRE D'AEROPORTS PEUT AVOIR CHANGER, 
    # IL FAUDRAIT DONC DIVISER EN 2 FONCTIONS, SOIT ON AJOUTE JUSTE LE CHEMIN 
    # SI LE NBR D'AEROPORT EST TOUJOURS LE MEME, SOIT SI ON CREE UN NOUVEAU AEROPORT, 
    # ALORS ON FAIT UN PEU COMME LA FONCTION D'AVANT POUR AGRANDIR LA MATRICE
    #######################################
    #
    def updateMatriceRoute(self, route=None): 
        # on recreer tout a chaque fois car c'est plus facile 
        # mais on peut ne pas faire comme ca, peut contre c'est un peu plus difficle
        n = len(self.unloackedAirports)
        self.matriceRoutes = [[float('inf')] * n for aiport in range(n)]
        #j'ai decouvert ca, c'est trop pratique, c'est des listes et des dictionnaires en compréhension
        # en gros "a" c'est chaque aeroport qui est enumeré de self.airports et ca met la value i un peu comme une boucle for
        airport_to_index = {a: i for i, a in enumerate(self.unloackedAirports)}

        for i in range(n):
            self.matriceRoutes[i][i] = 0

        for route in self.routes:
            i = airport_to_index[route.start_airport]
            j = airport_to_index[route.end_airport]
            self.matriceRoutes[i][j] = route.length
            self.matriceRoutes[j][i] = route.length

        # on ajoute la nouvelle route
        if route:
            i = airport_to_index[route.start_airport]
            j = airport_to_index[route.end_airport]
            self.matriceRoutes[i][j] = route.length
            self.matriceRoutes[j][i] = route.length


    #OPTIMISATION POSSIBLE : PAS PLUS DE 4 ESCALES PAR EXEMPLE
    def saveAllPathFromPath(self, path):
        # si on a un chemin [londres, paris, brest, new york]
        # alors on pourra enregistrer le chemin : 
        # londres new york, londres paris, londres brest, paris brest, paris new york, brest new york
        for i in range(len(path)):
            for j in range(i+1, len(path)):
                if (path[i].name, path[j].name) not in self.pathList.keys():
                    if (path[j].name, path[i].name) not in self.pathList.keys():
                        if len(path[i:j+1])<=utils.NOMBRE_MAXIMUM_ESCALE and len(path[i:j+1])>1:
                            self.pathList[(path[i].name, path[j].name)] = path[i:j+1]
