from airport import Airport
from greatcircle import GreatCircle
import pygame

class FlightRoute(pygame.sprite.Sprite):
    def __init__(self, start_airport: Airport, end_point, map_width, map_height, is_temp=False):
        super().__init__()
        self.start_airport:Airport = start_airport
        self.end_airport = end_point

        self.map_width = map_width
        self.map_height = map_height
        
        self.is_temp = is_temp

        if isinstance(self.end_airport, Airport):
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), (self.end_airport.x,self.end_airport.y), self.map_width, self.map_height)
        else:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), self.end_airport, self.map_width, self.map_height)

        self.image = pygame.Surface((map_width, map_height), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(0,0))

        self.draw()

    def update_final_point(self, new_final_point):
        self.end_airport = new_final_point
        if isinstance(self.end_airport, Airport):
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), (self.end_airport.x,self.end_airport.y), self.map_width, self.map_height)
        else:
            self.path = GreatCircle.generate_path_pts((self.start_airport.x, self.start_airport.y), self.end_airport, self.map_width, self.map_height)
        

    def draw(self):
        if len(self.path)>1:
            color = (0, 0, 0)
            if self.is_temp:
                color = (64, 64, 64)
            pygame.draw.lines(self.image, color, False, self.path, 1)
            
    def update(self):
        self.image.fill((0, 0, 0, 0))
        self.draw()


    
