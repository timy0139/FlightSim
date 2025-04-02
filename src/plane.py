import pygame
from flightroute import FlightRoute
from greatcircle import GreatCircle
import math
class Plane(pygame.sprite.Sprite):
    def __init__(self, route:FlightRoute, speed, dir=1):
        super().__init__()

        self.route = route

        self.startAirPort = route.start_airport
        self.endAirPort = route.end_airport
        self.speed = speed*1000
        self.routeLenght = self.route.length
        self.direction = dir
        
        
        self.image = pygame.Surface((10, 10), pygame.SRCALPHA)
        self.imageRot = self.image.copy()
        self.rect = self.image.get_rect()

        if dir ==1:
            self.start_lon, self.start_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.startAirPort.x, self.startAirPort.y, self.route.map_width, self.route.map_height)
            self.end_lon, self.end_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.endAirPort.x, self.endAirPort.y, self.route.map_width, self.route.map_height)
            self.position = (self.startAirPort.x, self.startAirPort.y)
        else:
            self.end_lon, self.end_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.startAirPort.x, self.startAirPort.y, self.route.map_width, self.route.map_height)
            self.start_lat_lon, self.start_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.endAirPort.x, self.endAirPort.y, self.route.map_width, self.route.map_height)
            self.position = (self.endAirPort.x, self.endAirPort.y)


        self.p1 = GreatCircle.spherical_to_cartesian_co_3d(self.start_lon, self.start_lat)
        self.p2 = GreatCircle.spherical_to_cartesian_co_3d(self.end_lon, self.end_lat)
        self.theta = GreatCircle.angular_distance(self.p1, self.p2)

        if dir == 1:
            self.progress = 0.0
        else:
            self.progress = 1.0



        self.framerate = 60 # variable temporaire envie l'initialisation d'un delta time qui permet de toujours aller a la meme vitesse peu import les fps

        self.progress_per_frame = self.speed_per_frame()


        self.draw()
        self.route.addPlane(self)


    def speed_per_frame(self):
        """Vitesse de progression par frame
        renommé pour eviter les conflits avec self.speed"""
        dureeTrajet = (self.routeLenght/self.speed)*3600
        progress_per_sec = 1.0/dureeTrajet
        return progress_per_sec/self.framerate
    
    def update_pos(self):
        t = max(0.0, min(1.0, self.progress))
        x,y,z = GreatCircle.parametrisationFormuleGreatCircle(self.theta, t, self.p1, self.p2)
        lon_in_rad, lat_in_rad = GreatCircle.cartesian_3d_to_spherical_co(x, y, z)
        lon = math.degrees(lon_in_rad)
        lat = math.degrees(lat_in_rad)

        self.position = GreatCircle.spherical_to_cartesian_co_2d(lon, lat, self.route.map_width, self.route.map_height)

    def updateDir(self):
        if self.progress>= 1.0:
            self.progress = 1.0
            self.direction = -1
        elif self.progress <= 0.0:
            self.progress = 0.0
            self.direction = 1

    def updateProgress(self):
        self.progress += self.progress_per_frame* self.direction
        self.updateDir()
    
    def draw(self):
        self.rect.center=self.position
        pygame.draw.polygon(self.image, (255, 0, 0), [(5, 0), (0, 10), (10, 10)])


    def update(self):
        self.updateProgress()
        self.update_pos()
        self.draw()