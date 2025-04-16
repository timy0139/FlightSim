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

        self.length = None

        self.planes = []

        if self.end_airport:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), (self.end_airport.x,self.end_airport.y), self.map_width, self.map_height)
            self.length = GreatCircle.great_circle_distance_cart_co_init(self.start_airport.x, self.start_airport.y, self.end_airport.x,self.end_airport.y, self.map_width, self.map_height)
        else:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), self.end_point, self.map_width, self.map_height)
            self.length = GreatCircle.great_circle_distance_cart_co_init(self.start_airport.x, self.start_airport.y, self.end_point[0], self.end_point[1], self.map_width, self.map_height)


        self.image = pygame.Surface((map_width, map_height), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(0,0))


        self.font = pygame.font.SysFont(None, 18)

        self.draw()

    def update_final_point(self, new_final_point):
        """Permet de generer les datas de la route pour l'affichage"""
        self.end_point = new_final_point
        if self.end_airport:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), (self.end_airport.x,self.end_airport.y), self.map_width, self.map_height)
            self.length = GreatCircle.great_circle_distance_cart_co_init(self.start_airport.x, self.start_airport.y, self.end_airport.x,self.end_airport.y, self.map_width, self.map_height)

        else:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), self.end_point, self.map_width, self.map_height)
            self.length = GreatCircle.great_circle_distance_cart_co_init(self.start_airport.x, self.start_airport.y, self.end_point[0], self.end_point[1], self.map_width, self.map_height)

    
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
            color = (0, 0, 0)
            if self.is_temp:
                color = (64, 64, 64)

            pygame.draw.lines(self.image, color, False, self.path, 1)

    def draw_text(self):
        """
        Si la ligne existe alors on affiche sa longueur en km au milieu de la route
        le posy_text - 10 sert a ce que le texte ne soit pas confondu avec la route mais un peu au dessus 
        """
        if self.length:

            text:str = f"{round(self.length)} km"
            text_surface = self.font.render(text, True, (0, 0, 0))
            #text, antialias, color, background(pas obligé)

            posx_text, posy_text = self.path[len(self.path)//2]

            text_rect = text_surface.get_rect(center=(posx_text, posy_text - 10))

            self.image.blit(text_surface, text_rect)


    def addPlane(self, plane):
        self.planes.append(plane)
    
    def removePlane(self, plane):
        if plane in self.planes:
            self.planes.remove(plane)

    def draw(self):
        """
        Dessine la ligne et le texte"""
        self.draw_line()
        self.draw_text()
            
    def update(self):
        self.image.fill((0, 0, 0, 0))
        self.draw()
