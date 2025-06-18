from airport import Airport
from greatcircle import GreatCircle
import pygame
import utils

class FlightRoute(pygame.sprite.Sprite):
    # mettre les fonctions ici permet de n'avoir à les charger qu'une seule fois 
    FONT = pygame.font.SysFont(None, 18) # on met ici comme ca, on charge qu'une seule fois
    COLOR_PERMANENT = (64, 64, 64) # couleur de la route permanente
    COLOR_TEMPORATY = (0,0,0) # couleur de la route temporaire

    def __init__(self, id, start_airport: Airport, end_airport: Airport, end_point, is_temp=True):
        super().__init__()
        self.start_airport:Airport = start_airport # aeroport de depart
        self.end_point = end_point # coordonné du point final si c'est une route temporaire
        self.end_airport:Airport | None = end_airport # aeroport de fin si ce n'est plus une route temportaire

        self.is_temp = is_temp # si c'est une route temporaire
        self.length = None # longueur de la route
        self.planes = [] # tous les avions présent sur la route
        
        self.id = id

        self.update_path_and_length()

        # la surface est tres grand et joue certainement un role
        # apres analyse, une bonne grosse partie du bug bien de cette ligne
        #self.image = pygame.Surface((utils.MAP_WIDTH, utils.MAP_HEIGHT), pygame.SRCALPHA).convert_alpha()

        # si je n'affiche rien et que je met la surface comme ca, j'ai quasiment aucun lag
        #self.image = pygame.Surface((0, 0), pygame.SRCALPHA).convert_alpha()
        #self.rect = self.image.get_rect(topleft=(0,0))


        x_min, y_min, surface_width, surface_height = self.calculate_surface_size()
        self.image = pygame.Surface((surface_width, surface_height), pygame.SRCALPHA).convert_alpha()
        self.rect = self.image.get_rect(topleft=(x_min,y_min))

        self.price = None # mise en place du prix
        self.setPrice()
        self.previousPrice = self.price # on cree cette variable afin de comparer le prix avec la frame d'avant pour ne pas réafficher
        #le texte a chaque fois si on l'a deja affiché et qu'il n'a pas changé
        
        if not self.is_temp:
            self.draw_line()


    def getDeparture(self):
        return self.start_airport
    
    def getArrival(self):
        return self.end_airport
    
    def getPlanes(self):
        return self.planes
    
    def getId(self):
        return self.id
    
    def calculate_surface_size(self):
        #xmin et y_min = minimum dans les points du chemin
        if not self.path or len(self.path) == 0:
            return (0,0,0,0)

        min_x = min(p[0] for p in self.path) 
        min_y = min(p[1] for p in self.path) 
        max_x = max(p[0] for p in self.path) 
        max_y = max(p[1] for p in self.path) 

        width = max_x-min_x+1
        height = max_y-min_y+1

        if self.is_temp:
            # on retourne avec une marge d'erreur car on souhaite afficher le texte du prix de la ligne quand elle est temporaire
            return (min_x-20,min_y-20, width+40, height+40)
        
        return (min_x,min_y, width, height)

    def update_path_and_length(self):
        # on creer le chemin et on calcul la longueur de notre route
        # si on a un aeroport, c'est a dire, si cette route n'est pas temporaire
        if self.end_airport:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), (self.end_airport.x,self.end_airport.y))
            self.length = GreatCircle.great_circle_distance_cart_co_init(self.start_airport.x, self.start_airport.y, self.end_airport.x,self.end_airport.y)
        else:
            # ou, si la route est temporaire
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), self.end_point)
            self.length = GreatCircle.great_circle_distance_cart_co_init(self.start_airport.x, self.start_airport.y, self.end_point[0], self.end_point[1])

        # il faut donc update la surface
        x_min, y_min, surface_width, surface_height = self.calculate_surface_size()
        self.image = pygame.Surface((surface_width, surface_height), pygame.SRCALPHA).convert_alpha()
        self.rect = self.image.get_rect(topleft=(x_min,y_min))


    def getLength(self):
        return self.length
    
    def setPrice(self):
        # setup du prix
        self.price = int(self.length) *500

    def getPrice(self):
        return self.price
    
    def update_final_point(self, new_final_point):
        # on met a jour la route quand le point final est mis a jour
        self.end_point = new_final_point
        self.update_path_and_length()
    
    def is_select_point_near_from_route(self, points, min_dist):
        """
        Permet de calculer la distance entre un clique et la route grace a un projeté orthogonal
        afin de savoir si le joueur a cliqué sur la route ou pas
        """

        if self.is_temp or not self.path:
            return False

        x, y = points

        for pts in range(len(self.path)-1):
            x1, y1 = self.path[pts]
            x2, y2 = self.path[pts+1]

            vectP1P2 = (x2-x1, y2-y1)
            vectPT1_P1 = (x-x1, y-y1)

            produit_scalaire = vectP1P2[0]*vectPT1_P1[0] + vectP1P2[1]*vectPT1_P1[1]
            normeP1P2 = (vectP1P2[0]**2 + vectP1P2[1]**2)**0.5

            projection_orthogonale = produit_scalaire/(normeP1P2**2)
            #(on projete le vecteur allant du pts initial de la droite vers le pts selectionné sur la courbe)
            # = u.v/u.u dans la direction de u

            projection_orthogonale = max(0, min(1, projection_orthogonale)) # on s'assure que c'est normalisé
            # du coup, si on est a 0, ca veut dire que pt est sur le point du debut de la courbe et si 1, sur le point de fin de la courbe

            #on recupere les coordonnées du pts projeté :
            x_projete = x1 + projection_orthogonale*(x2-x1)
            y_projete = y1 + projection_orthogonale*(y2-y1)

            # maintenant, on calcul la distance entre le pt d'origine et se point
            # ca represente la distance la plus courte entre le pt et la droite dcp

            dist = ((x-x_projete)**2+(y-y_projete)**2)**0.5

            if dist <= min_dist:
                return True
 
        return False

    def draw_line(self):
        """
        Dessine la ligne si elle existe"""
        if len(self.path)>1:
            color = self.COLOR_TEMPORATY
            if self.is_temp:
                color = self.COLOR_TEMPORATY

            # il faut donc refaire les points, car avant self.image prenait tout la carte donc les coordonnées local et global des points etaient les memes
            # or, ce n'est plus le cas, il faut donc mettre les points en coordonnées local par rapport a self.image

            local_path = [(p[0]-self.rect.left, p[1]-self.rect.top) for p in self.path]
            pygame.draw.aalines(self.image, color, False, local_path, 1)

    def draw_text(self):
        """
        Si la ligne existe alors on affiche son prix au milieu de la route
        le posy_text - 10 sert a ce que le texte ne soit pas confondu avec la route mais un peu au dessus 
        """
        if self.price and self.is_temp:
            text:str = f"{round(self.price)}"
            text_surface = self.FONT.render(text, True, (0, 0, 0)).convert_alpha()
            #text, antialias, color, background(pas obligé)
            posx_text, posy_text = self.path[len(self.path)//2]
            
            text_rect = text_surface.get_rect(center=(posx_text-self.rect.left, posy_text-self.rect.top - 10))

            self.image.blit(text_surface, text_rect)


    def resetPlane(self):
        self.planes.clear()

    def addPlane(self, plane):
        self.planes.append(plane)

    def getNumberOfPlanes(self):
        return len(self.planes)
    
    def getPlanes(self):
        return self.planes
    
    def removePlane(self, plane):
        if plane in self.planes:
            self.planes.remove(plane)

    def draw(self):
        """
        Dessine la ligne et le texte"""
        self.setPrice()
        if self.previousPrice != self.price:
            self.image.fill((0, 0, 0, 0))
            self.previousPrice = self.price
            self.draw_text()
        self.draw_line() 
            
    def update(self):
        if self.is_temp: # fait une petite optimisation
            self.draw()
