import pygame
from flightroute import FlightRoute

class Plane(pygame.sprite.Sprite):
    def __init__(self, route: FlightRoute, speed, dir):
        super().__init__()

        self.route = route
        self.speed = speed
        self.direction = dir

        self.x = route.start_airport.x
        self.y = route.start_airport.y

    
    def draw():
        pass

    def update():
        pass