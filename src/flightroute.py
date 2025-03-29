from airport import Airport
from greatcircle import GreatCircle
import pygame

class FlightRoute(pygame.sprite.Sprite):
    def __init__(self, start_airport: Airport, end_airport, end_point, map_width, map_height, is_temp=True):
        super().__init__()
        self.start_airport:Airport = start_airport
        self.end_point = end_point
        self.end_airport:Airport | None = end_airport

        self.map_width = map_width
        self.map_height = map_height
        
        self.is_temp = is_temp

        if self.end_airport:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), (self.end_airport.x,self.end_airport.y), self.map_width, self.map_height)
        else:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), self.end_point, self.map_width, self.map_height)

        self.image = pygame.Surface((map_width, map_height), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(0,0))

        self.draw()

    def update_final_point(self, new_final_point):
        self.end_point = new_final_point
        if self.end_airport:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), (self.end_airport.x,self.end_airport.y), self.map_width, self.map_height)
        else:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), self.end_point, self.map_width, self.map_height)
    
    def is_select_point_near_from_route(self, points, min_dist):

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
        



    def draw(self):
        if len(self.path)>1:
            color = (0, 0, 0)
            if self.is_temp:
                color = (64, 64, 64)
            pygame.draw.lines(self.image, color, False, self.path, 1)
            
    def update(self):
        self.image.fill((0, 0, 0, 0))
        self.draw()
