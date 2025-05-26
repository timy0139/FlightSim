import pygame
from flightroute import FlightRoute
from greatcircle import GreatCircle
from touristGroup import TouristGroup
from player import Player
import math
class Plane(pygame.sprite.Sprite):
    def __init__(self, route:FlightRoute, screen, player,dir=1):
        super().__init__()
        self.player:Player = player
        self.route = route
        self.screen = screen

        self.startAirPort = route.start_airport
        self.level = 1
        self.levelMax = 6
        self.endAirPort = route.end_airport
        self.speedIni = {1 : 400,
                         2 : 500,
                         3 : 600,
                         4 : 700,
                         5 : 800,
                         6 : 1000}
        self.speed ={1 : 400000,
                    2 : 500000,
                    3 : 600000,
                    4 : 700000,
                    5 : 800000,
                    6 : 1000000}
        self.routeLenght = self.route.length
        self.direction = dir

        

        self.prix_amelioration = {2 : 800000,
                                  3 : 1200000,
                                  4 : 1800000,
                                  5 : 2500000,
                                  6 : 3500000
                                 }
        
        self.cout_operationel = {1 : 30,
                                 2 : 35,
                                 3 : 40,
                                 4 : 50,
                                 5 : 60,
                                 6 : 75
                                }

        self.imageInit = pygame.Surface((10, 10), pygame.SRCALPHA)
        pygame.draw.polygon(self.imageInit, (255, 0, 0), [(5, 0), (0, 10), (10, 10)])  # Triangle pointant vers le haut
        self.image = self.imageInit.copy()  # Image pivotée
        self.rect = self.image.get_rect()


        self.prevPos = None

        if dir ==1:
            self.start_lon, self.start_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.startAirPort.x, self.startAirPort.y)
            self.end_lon, self.end_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.endAirPort.x, self.endAirPort.y)
            self.position = (self.startAirPort.x, self.startAirPort.y)
        else:
            self.end_lon, self.end_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.startAirPort.x, self.startAirPort.y)
            self.start_lat_lon, self.start_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.endAirPort.x, self.endAirPort.y)
            self.position = (self.endAirPort.x, self.endAirPort.y)


        self.p1 = GreatCircle.spherical_to_cartesian_co_3d(self.start_lon, self.start_lat)
        self.p2 = GreatCircle.spherical_to_cartesian_co_3d(self.end_lon, self.end_lat)
        self.theta = GreatCircle.angular_distance(self.p1, self.p2)

        if dir == 1:
            self.progress = 0.0
        else:
            self.progress = 1.0

        #self.framerate = 60 # variable temporaire envie l'initialisation d'un delta time qui permet de toujours aller a la meme vitesse peu import les fps
        #Creation du delta time
        #self.progress_per_frame = self.speed_per_frame()
        self.progress_per_second = self.calculate_progress_per_second()

        self.isLoadingTourists = False
        self.stopTimeRemaining = 0.0

        self.capacity = {1 : 20,
                         2 : 40,
                         3 : 75,
                         4 : 120,
                         5 : 160,
                         6 : 220
                         }
        self.listeTouristes = []
        self.nbTourist = 0

        self.update()
        self.route.addPlane(self)



        #self.onPlaneArrivesToAirport(self.startAirPort)# pour que quand l'avion soit crée, on recupere directement des touristes à l'aeroport de base
        #fonctionne pas

    def get_upgrade_price(self,new_level):
        return self.prix_amelioration[new_level]
    
    def getLevel(self):
        return self.level
    
    def getCapacity(self):
        return self.capacity[self.level]
    
    def getNbTourist(self):
        return self.nbTourist
    
    def getDirection(self):
        return self.direction

    def getStartAirport(self):
        return self.startAirPort   

    def getEndAirport(self):
        return self.endAirPort
    
    def getSpeed(self):
        return self.speedIni[self.level]
    
    def getLevelMax(self):
        return self.levelMax
    
    def setprogress_per_second(self,val):
        self.progress_per_second = val
        
    def upgrade(self):
        if self.level < self.levelMax:
            self.level += 1

    def getProportionRemplissage(self):
        return self.nbTourist / self.capacity[self.level]
    
    def win_revenu(self):
        gain = self.nbTourist * int(self.routeLenght) * 1.5 * (1+(0.2*self.level))
        depense =int(self.routeLenght)*self.cout_operationel[self.level]
        if gain-depense < 1000:
            revenu = 1000
        else:
            revenu = gain-depense
        self.player.gain(revenu)
        
    def calculate_progress_per_second(self):
        """Progresse par seconde par rapport a la vitesse et la longueur de la route"""
        dureeTrajet = (self.routeLenght/self.speed[self.level])*3600
        progress_per_sec = 1.0/dureeTrajet
        return progress_per_sec
    
    def update_pos(self):
        self.prevPos = self.position[:]
        t = max(0.0, min(1.0, self.progress))
        x,y,z = GreatCircle.parametrisationFormuleGreatCircle(self.theta, t, self.p1, self.p2)
        lon_in_rad, lat_in_rad = GreatCircle.cartesian_3d_to_spherical_co(x, y, z)
        lon = math.degrees(lon_in_rad)
        lat = math.degrees(lat_in_rad)

        self.position = GreatCircle.spherical_to_cartesian_co_2d(lon, lat)

    def updateDir(self):
        if self.progress>= 1.0:
            self.progress = 1.0
            self.direction = -1
            self.win_revenu()
            #print("vitesse",self.progress_per_second)
            self.onPlaneArrivesToAirport(self.endAirPort)
        elif self.progress <= 0.0:
            self.progress = 0.0
            self.direction = 1
            self.win_revenu()
            self.onPlaneArrivesToAirport(self.startAirPort)

    def updateProgress(self):
        deltatime_secondes = self.screen.get_delta_time() / 1000 #pour mettre en seconde
        if not self.isLoadingTourists:
            self.progress += self.progress_per_second*deltatime_secondes* self.direction
            self.updateDir()
        else:
            self.stopTimeRemaining -= deltatime_secondes
            if self.stopTimeRemaining <= 0:
                self.isLoadingTourists = False

    def updateRotation(self):
        if self.prevPos is None:  
            return
        
        dx = self.position[0] - self.prevPos[0]
        dy = self.position[1] - self.prevPos[1]

        angle_rad = math.atan2(dy, dx)
        angle = math.degrees(angle_rad)+90 # +90 adaption arbitraire pour avoir la pointe dans le bon sens initialement

        self.image = pygame.transform.rotate(self.imageInit, -angle)
        #evite que la position de l'avion soit impacté par sa rotation (probleme de barycentre sinon)
        old_center = self.rect.center
        self.rect = self.image.get_rect()
        self.rect.center = old_center


    def onPlaneArrivesToAirport(self, airport):

        # detection de l'aeroport où on est et le suivant afin de savoir qu'elle touriste recuperer
        currentAirport = airport
        nextAirport = airport # juste pour eviter d'etre a None
        if currentAirport.name == self.startAirPort.name:
            nextAirport = self.endAirPort
        else:
            nextAirport = self.startAirPort

            
        self.putTouristDownAtAirport(currentAirport)
        self.putTouristInThePlan(currentAirport, nextAirport)

        #print(f"{currentAirport.name} :=> {nextAirport.name}")

    def putTouristDownAtAirport(self, currentAirport):
        currentAirport.addTouristeWhenPlaneArrives(self.listeTouristes)
        self.nbTourist = 0
        self.listeTouristes = []
        pass

    def putTouristInThePlan(self, airport, dest):
        #
        # A FAIRE : 
        # si l'aeroport d'en face est plein est ce qu'on prend des voyageurs ??
        # 

        #
        # X A FAIRE X : FAIT
        # QUAND L'AVION CHARGE, IL FAUT LE FAIRE S'ARRETER, 1SEC SI CHARGE A 100%, 0.5 SI A 50% ET PROPORTIONNALITE
        #
        touristFromAirport = airport.getTouristListByNextConnection(dest)

        for touristGrp in touristFromAirport:
            if touristGrp.getPopulation() + self.nbTourist <= self.capacity[self.level]:
                self.listeTouristes.append(TouristGroup(touristGrp.getPopulation(), touristGrp.getDestination(), touristGrp.getNextConnection()))
                self.nbTourist += touristGrp.getPopulation()
            elif touristGrp.getPopulation() + self.nbTourist >= self.capacity[self.level]:
                self.listeTouristes.append(TouristGroup(self.capacity[self.level]-self.nbTourist, touristGrp.getDestination(), dest))
                self.nbTourist = self.capacity[self.level]

            if self.nbTourist == self.capacity[self.level]:
                #print(f"{airport.name} : {[str(tourist) for tourist in self.listeTouristes]}")
                airport.removeTourist(self.listeTouristes.copy()) # le copy est necessaire, sinon, je sais pas pourquoi mais dans la fonction ca modifie directement listeTouristes
                return self.listeTouristes
        
        if self.nbTourist > 0:
            ratio = self.nbTourist / self.capacity[self.level]
            self.stopTimeRemaining = ratio * 1.0 # si jamais on veut changer apres
            self.isLoadingTourists = True


        #print(f"Aeroport de depart : {airport.name} : {[str(tourist) for tourist in self.listeTouristes]}")
        airport.removeTourist(self.listeTouristes.copy()) # le copy est necessaire, sinon, je sais pas pourquoi mais dans la fonction ca modifie directement listeTouristes
        return self.listeTouristes

        #print(f" => {[str(tourist) for tourist in touristsList]}")
        #print(touristsFromAirport)

    def draw(self):
        self.rect.center=self.position

    def update(self):
        self.updateProgress()
        if not self.isLoadingTourists:
            self.update_pos()
            self.updateRotation()
            self.draw()