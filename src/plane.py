import pygame
from flightroute import FlightRoute
from greatcircle import GreatCircle
from touristGroup import TouristGroup
from player import Player
import math
import json
import numpy as np


class Plane(pygame.sprite.Sprite):
    rotation_cache_liste = [] # liste de 7 sous listes pour stocker les images des 7 niveaux d'avion differents
    angle_step = 5

    @classmethod
    def initialize_rotation_cache(avion):
        # on precalcul toutes les images de rotation pour aller plus vite plus tard
        # et on les stockes avant le init, comme ca, on le realise une seule fois et apres c'est bon
        if avion.rotation_cache_liste == []:
            for i in range(1,8):
                rotation_cache = {}

                niveau = "Bonus" if i == 7 else i
                image_init = pygame.Surface((10, 10), pygame.SRCALPHA)
                image_init = pygame.image.load(f"../assets/images/planes/level{niveau}.png").convert_alpha()
                #pygame.draw.polygon(image_init, (255, 0, 0), [(5, 0), (0, 10), (10, 10)])  # Triangle pointant vers le haut
                for angle in range(0, 360, avion.angle_step):
                    rotated_image = pygame.transform.rotate(image_init, -angle).convert_alpha()
                    image_scaled = pygame.transform.smoothscale(rotated_image, (30,30))
                    rotation_cache[angle] = image_scaled
                avion.rotation_cache_liste.append(rotation_cache)


    def __init__(self, route:FlightRoute, screen, player,dir=1):
        super().__init__()

        #lecture du fichier json
        with open("game_data.json") as f:
            data = json.load(f)
        plane_data = data["plane"]

        #les clefs sont des strings donc on les convertit
        self.speedIni = {int(clef): value for clef, value in plane_data["speedIni"].items()}
        self.speed = {int(clef): value for clef, value in plane_data["speed"].items()}
        self.prix_amelioration = {int(clef): value for clef, value in plane_data["prix_amelioration"].items()}
        self.cout_operationel = {int(clef): value for clef, value in plane_data["cout_operationel"].items()}
        self.capacity = {int(clef): value for clef, value in plane_data["capacity"].items()}
        self.routeLenght = self.route.length
        self.direction = dir

        # on calcul les images en cache si on l'a jamais fait avant
        

        self.player:Player = player # data du player
        self.route = route # la route sur laquelle l'avion est
        self.screen = screen # screen

        self.startAirPort = route.start_airport # aeroport de depart
        self.endAirPort = route.end_airport # aeroport d'arrivé

        self.level = 1 # niveau de l'avion maximal
        self.levelMax = 7 # niveau de l'avion minimum

        if Plane.rotation_cache_liste == []:
            Plane.initialize_rotation_cache()

        # vitesse de l'avion en fonction des ameliorations en kmh
        self.speedIni = {1 : 400,
                         2 : 500,
                         3 : 600,
                         4 : 700,
                         5 : 800,
                         6 : 1000,
                         7 : 1500
                         }
        
        # vitesse de l'avion pour que ce soit plus jouable
        self.speed ={1 : 400000,
                    2 : 500000,
                    3 : 600000,
                    4 : 700000,
                    5 : 800000,
                    6 : 1000000,
                    7 : 1500000,
                    }
        
        # longueur de la route
        self.routeLenght = self.route.getLength()
        self.direction = dir # direction de l'avion : 1 si de self.startAirport à self.endAirport, -1 sinon
        self.last_angle = None  # on stock le dernier angle, comme ca on ne met pas a jour l'angle a chaque fois pour optimiser 
        self.seuil_angle = 5  # seuil pour changement le chgmt d'angle

        # prix de l'avion en fonction du niveau
        self.prix_amelioration = {2 : 800000,
                                  3 : 1200000,
                                  4 : 1800000,
                                  5 : 2500000,
                                  6 : 3500000,
                                  7 : 4500000, 
                                 }
        # combien coute l'avion par km de fonctionnement afin de calculer combien ca rapporte
        self.cout_operationel = {1 : 30,
                                 2 : 35,
                                 3 : 40,
                                 4 : 50,
                                 5 : 60,
                                 6 : 75,
                                 7 : 80,
                                }


        # image de l'avion
        
        self.image = Plane.rotation_cache_liste[self.level-1][0]
        #pygame.draw.polygon(self.image, (255, 0, 0), [(5, 0), (0, 10), (10, 10)])  # Triangle pointant vers le haut
        # image copier pour y operer une rotation
        self.image = self.image.copy()
        self.rect = self.image.get_rect()


        self.prevPos = None # position precedente

        # mise en place des coordonnées de depart et d'arrivé en fonction de plusieurs parametre
        if dir ==1:
            self.start_lon, self.start_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.startAirPort.x, self.startAirPort.y)
            self.end_lon, self.end_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.endAirPort.x, self.endAirPort.y)
            self.position = (self.startAirPort.x, self.startAirPort.y)
        else:
            self.end_lon, self.end_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.startAirPort.x, self.startAirPort.y)
            self.start_lat_lon, self.start_lat = GreatCircle.cartesian_map_co_to_spherical_co(self.endAirPort.x, self.endAirPort.y)
            self.position = (self.endAirPort.x, self.endAirPort.y)

        # mise en place de constante pour le calcul du chemin à empreinter car le chemin n'est pas une droite etant donné que la terre est une sphere
        self.p1 = GreatCircle.spherical_to_cartesian_co_3d(self.start_lon, self.start_lat)
        self.p2 = GreatCircle.spherical_to_cartesian_co_3d(self.end_lon, self.end_lat)
        self.theta = GreatCircle.angular_distance(self.p1, self.p2)

        if dir == 1:
            self.progress = 0.0
        else:
            self.progress = 1.0

        # progression de l'avion par seconde
        self.progress_per_second = self.calculate_progress_per_second()

        # bool pour savoir si l'avion est en train de charger des passagers
        self.isLoadingTourists = False
        # temps qu'il reste pour charger les passagers
        self.stopTimeRemaining = 0.0 


        # capacité de l'avion en fonction de son niveau
        self.capacity = {1 : 20,
                         2 : 40,
                         3 : 75,
                         4 : 120,
                         5 : 160,
                         6 : 220,
                         7 : 150
                         }
        # la liste de tous les touristes

        self.listeTouristes = []
        # nombre de touriste au total
        self.nbTourist = 0

        self.update()
        # on ajoute l'avion a une route
        self.route.addPlane(self)


    def precalcul_trajectoire(self):
        pass
        # on cherche a creer un systeme qui précalcul le chemin car c'est toujours le meme
        # je ne sais pas trop comment mettre ca en place vu qu'on fait avec une vitesse reel independante du nombre de fps
        # A FAIRE
        #progress = 0
        #chemin=[]
        #while progress < 1:
        #    x,y,z = GreatCircle.parametrisationFormuleGreatCircle(self.theta, progress, self.p1, self.p2)
        #    lon_in_rad, lat_in_rad = GreatCircle.cartesian_3d_to_spherical_co(x, y, z)
        #    lon = math.degrees(lon_in_rad)
        #    lat = math.degrees(lat_in_rad)
        #    progress += self.progress_per_second()
        #self.position = GreatCircle.spherical_to_cartesian_co_2d(lon, lat)

        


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

            self.image = Plane.rotation_cache_liste[self.level-1][self.last_angle or 0].copy()
            old_center = self.rect.center
            self.rect = self.image.get_rect()
            self.rect.center = old_center




    def getProportionRemplissage(self):
        return self.nbTourist / self.capacity[self.level]
    
    def win_revenu(self):
        # fonction qui calcul le combien un avion va rapporter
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
        # on calcul la position suivant de l'avion
        self.prevPos = self.position[:]
        t = max(0.0, min(1.0, self.progress))
        x,y,z = GreatCircle.parametrisationFormuleGreatCircle(self.theta, t, self.p1, self.p2)
        lon_in_rad, lat_in_rad = GreatCircle.cartesian_3d_to_spherical_co(x, y, z)
        lon = math.degrees(lon_in_rad)
        lat = math.degrees(lat_in_rad)

        self.position = GreatCircle.spherical_to_cartesian_co_2d(lon, lat)

    def updateDir(self):
        # on met a jour la direction

        # si self.progress = 1, alors on est arrivé a l'aeroport final donc on depose et on charge les passagers puis on redemarre en changeant de direction
        if self.progress>= 1.0:
            self.progress = 1.0
            self.direction = -1
            self.win_revenu()
            self.onPlaneArrivesToAirport(self.endAirPort)
        # meme fonction, si self.progress = 0, alors on est arrivé a l'autre aeroprt
        elif self.progress <= 0.0:
            self.progress = 0.0
            self.direction = 1
            self.win_revenu()
            self.onPlaneArrivesToAirport(self.startAirPort)

    def updateProgress(self):
        # on met a jour le progresse
        deltatime_secondes = self.screen.get_delta_time() / 1000 #pour mettre en seconde

        # si on ne charge pas
        if not self.isLoadingTourists:
            self.progress += self.progress_per_second*deltatime_secondes* self.direction
            self.updateDir()
        else:
            # si on charge
            self.stopTimeRemaining -= deltatime_secondes
            if self.stopTimeRemaining <= 0:
                self.isLoadingTourists = False

    def updateRotation(self):
        # c'est ici qu'on update la rotation
        if self.prevPos is None:  
            return
        
        dx = self.position[0] - self.prevPos[0] # deplacement en x
        dy = self.position[1] - self.prevPos[1] # deplacement en y

        angle_rad = math.atan2(dy, dx)
        angle = math.degrees(angle_rad)+90 # +90 adaption arbitraire pour avoir la pointe dans le bon sens initialement

        #on arrondi a l'angle le plus proche des angles pré calculé dans le cache
        # si on a un angle de 42° avec step de 5 : 52/5=8.4 le round = 8, *self.angle_step = 8*5 = 40deg et %360 car c'est un cercle
        angle_round = round(angle/self.angle_step) * self.angle_step%360

        # on limite le calcul
        if self.last_angle == None or abs(angle_round - self.last_angle) >= self.seuil_angle:
            #self.image = pygame.transform.rotate(self.imageInit, -angle)
            #self.image = self.rotation_cache[angle_round]
            self.image = self.rotation_cache_liste[self.level-1][angle_round]
            #evite que la position de l'avion soit impacté par sa rotation (probleme de barycentre sinon)
            old_center = self.rect.center
            self.rect = self.image.get_rect()
            self.rect.center = old_center
            self.last_angle = angle_round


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
        # cette fonction gere les touristes qui doivent prendre cet avion

        # d'abord on recupere tous les touristes de l'aeroport qui veulent aller à l'aeroport de destination de notre avion
        touristFromAirport = airport.getTouristListByNextConnection(dest)


        for touristGrp in touristFromAirport: # pour chaque groupe de touriste

            # si tout le monde tiens dans l'avion alors on les ajouts simplement a l'avion
            if touristGrp.getPopulation() + self.nbTourist <= self.capacity[self.level]:
                self.listeTouristes.append(TouristGroup(touristGrp.getPopulation(), touristGrp.getDestination(), touristGrp.getNextConnection()))
                self.nbTourist += touristGrp.getPopulation()
            # si ce n'est pas le cas, imaginons qu'il reste 4 places et que c'est un groupe de 7, alors on en prend 4 et on en laisse 3 à l'aeroport
            elif touristGrp.getPopulation() + self.nbTourist >= self.capacity[self.level]:
                self.listeTouristes.append(TouristGroup(self.capacity[self.level]-self.nbTourist, touristGrp.getDestination(), dest))
                self.nbTourist = self.capacity[self.level]

            # si l'avion est plein alors on repart de l'autre coté
            if self.nbTourist == self.capacity[self.level]:
                #print(f"{airport.name} : {[str(tourist) for tourist in self.listeTouristes]}")
                airport.removeTourist(self.listeTouristes.copy()) # le copy est necessaire, sinon, je sais pas pourquoi mais dans la fonction ca modifie directement listeTouristes

                # et on attend X secondes (pour l'instant 1, a voir avec l'equilibrage) pour simuler le chargement d'un avion
                self.stopTimeRemaining = 1 * 1.0 # le ration = 1 vu que l'avion est complet
                self.isLoadingTourists = True

                return self.listeTouristes # pour arreter la boucle for
        
        # si il y a des touristes, on calcul le temps que l'avion va prendre pour charger les passagers
        if self.nbTourist > 0:
            ratio = self.nbTourist / self.capacity[self.level]
            self.stopTimeRemaining = ratio * 1.0 # si jamais on veut changer apres
            self.isLoadingTourists = True


        #print(f"Aeroport de depart : {airport.name} : {[str(tourist) for tourist in self.listeTouristes]}")
        # puis a la fin, on supprime les touristes de l'aeroport qui sont maintenant dans l'avion
        airport.removeTourist(self.listeTouristes.copy()) # le copy est necessaire, sinon, je sais pas pourquoi mais dans la fonction ca modifie directement listeTouristes
        return self.listeTouristes

        #print(f" => {[str(tourist) for tourist in touristsList]}")
        #print(touristsFromAirport)

    def draw(self):
        # mise a jour du barycentre de notre avion
        self.rect.center=self.position

    def update(self):
        # update de l'avion
        self.updateProgress()
        if not self.isLoadingTourists:
            self.update_pos()
            self.updateRotation()
            self.draw()