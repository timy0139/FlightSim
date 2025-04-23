from greatcircle import GreatCircle

class AirportManager:
    """cette class a pour objectif de generer les aeroports dans le globalité
    ici seront regroupé tous les aeroports et routes existantes et dans cette class seront present des static method utilise pour le tourisme
    Par exemple, trouver le chemin entre 2 aeroports"""
    def __init__(self):
        self.airports = [] #paris, Lyon, dijon
        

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
        

    def getAirports(self):
        return self.airports
    
    def getRoutes(self):
        return self.routes
    
    def addAirport(self, airport):
        self.airports.append(airport)
        self.updateDistanceMatrice(airport)

    def addRoute(self, route):
        self.routes.append(route) #petite erreur d'inattention, avant c'etait self.airport
        # on remet les chemin deja calculé à 0 car on a mis a jour les routes
        self.updateMatriceRoute(route)
        self.pathList = {}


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
                
                final_airport = self.airports[i]

                if final_airport == airport:
                    distance = 0
                else: 
                    distance = GreatCircle.great_circle_distance_cart_co_init(airport.x, airport.y, final_airport.x, final_airport.y)

                if i != len(self.matriceDistance): # evite le conflit quand i = au dernier index [-1]
                    self.matriceDistance[i].append(distance)#la distance

                self.matriceDistance[-1][i]=distance #le ieme indice de la derniere ligne, est egal au dernier indice de la ligne i car matrice carré et symetrique
        #print(self.airports[-1].name)
        #print(self.matriceDistance)

    def updateMatriceRoute(self, route): 
        # on recreer tout a chaque fois car c'est plus facile 
        # mais on peut ne pas faire comme ca, peut contre c'est un peu plus difficle
        n = len(self.airports)
        self.matriceRoutes = [[float('inf')] * n for aiport in range(n)]
        #j'ai decouvert ca, c'est trop pratique, c'est des listes et des dictionnaires en compréhension
        # en gros "a" c'est chaque aeroport qui est enumeré de self.airports et ca met la value i un peu comme une boucle for
        airport_to_index = {a: i for i, a in enumerate(self.airports)}
        
        for i in range(n):
            self.matriceRoutes[i][i] = 0
        for route in self.routes:
            i = airport_to_index[route.start_airport]
            j = airport_to_index[route.end_airport]
            self.matriceRoutes[i][j] = route.length
            self.matriceRoutes[j][i] = route.length

        print(airport_to_index)