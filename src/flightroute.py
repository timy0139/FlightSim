from airport import Airport
from greatcircle import GreatCircle
import pygame

class FlightRoute(pygame.sprite.Sprite):
    def __init__(self, start_airport: Airport, end_airport: Airport, map_width, map_height):
        super().__init__()
        self.start_airport:Airport = start_airport
        self.end_airport:Airport = end_airport

        self.path = GreatCircle.generate_path_pts(start_airport, end_airport, map_width, map_height)
        print(f"FlightRoute path: {self.path}")
        print(f"aeroport de depart : {self.start_airport.x}, {self.start_airport.y} ")
        print(f"aeroport d'arrivée : {self.end_airport.x}, {self.end_airport.y} ")

        self.image = pygame.Surface((map_width, map_height), pygame.SRCALPHA)
        self.rect = self.image.get_rect(topleft=(0,0))
        
        # Draw the path on the image
        self.draw()
        

    def draw(self):
        if len(self.path)>1:
            pygame.draw.lines(self.image, (0,0,0), False, self.path, 1)
            
    def update(self):
        self.image.fill((0, 0, 0, 0))  # Clear with transparency
        self.draw()


    
