from screen import Screen
from map import Map
from menu import Menu
import sys
import pygame
from airport import Airport
from flightroute import FlightRoute
from plane import Plane
from airportManager import AirportManager
import utils
from airportMenu import AirportMenu
from routeMenu import RouteMenu
from planeMenu import PlaneMenu
from countryMenu import CountryMenu
from player import Player
from greatcircle import GreatCircle
from countryManager import CountryManager
from notification import Notification
import random
from statisticsMenu import StatisticsMenu
import datetime

class Game:
    def __init__(self):
        self.activePlayer = 2
        self.running = False
        self.loading = True

        self.screen = Screen()
        self.player:Player = Player(self.screen, self) # dans player on envoie game pour recuperer la position du dernier clique au moment de joueur l'animation
        self.countryManager = CountryManager()
        self.airportManager = AirportManager()
        self.map = Map(self.screen, self.airportManager, self.countryManager, self.activePlayer)
        self.menu = Menu(self.screen, self.airportManager, self.countryManager, self.player, self.map, self.activePlayer)
        self.dragging = False
        self.last_mouse_pos = (0, 0)


        self.selected_first_airport = None  
        self.temporary_route = None
        self.routeASave = None


        self.airport_menu:AirportMenu|None = None
        self.route_menu:RouteMenu|None = None
        self.plane_menu:PlaneMenu|None = None
        self.country_menu:CountryMenu|None = None
        self.isHudShow = False

        self.hoverCountry = None # le pays qui est hover actuellement
        self.last_hover_check = 0.0 # temps de la derniere fois où on a fait le check du hover


        self.last_click_co = (0,0) # on recupere ici les coordonnées du dernier clique afin de gerer une animation avec les gemmes
        # (au clique gauche)
        self.airportFull = []
        self.timer = 0.0

        # creation du tuto
        # suivant = False, cela signifie que on peut pas aller sur la box de dialogue suivante, il faut réaliser la mission
        


        
        self.notification = Notification(self.screen, "tuto", [
            {"Titre": "Bienvenue !",               "Suivant":True,    "Texte": "Bienvenue sur FlightSim !\nJe suis votre guide pour\ncette aventure !"},
            {"Titre": "Achetez un pays",           "Suivant":False,   "Texte": "Cliquez sur un pays pour commencer.\nPuis, achetez le"},
            {"Titre": "Développez vos aéroports",  "Suivant":False,   "Texte": "Cliquez sur un aéroports \nLes touristes arrivent automatiquement\nselon sa réputation (étoiles) et son niveau"}, 
            {"Titre": "Quitter un menu",           "Suivant":True,    "Texte": "Pour quitter le menu,\ncliqué a coté de son interface"},
            {"Titre": "Créez une ligne de vol",    "Suivant":False,   "Texte": "Reliez 2 aeroports en cliquant sur l'un\nPuis en maintenant le clique gauche vers l'autre\nValidez pour créer pour première ligne de vol."} ,
            {"Titre": "Améliorez vos avions",      "Suivant":False,   "Texte": "Cliquez sur une ligne de vol.\nSélectionnez un avion. Cliquez sur le bouton\nen bas à droite pour l'améliorer."},
            {"Titre": "Capture d'ecran",           "Suivant":True,    "Texte": "Vous pouvez effectuer une capture\nd'écran de la totalité de\nvotre carte en appuyant sur P"},
            {                                      "Suivant":True,    "Texte": "Bon vol sur FlightSim !"}

            ], animationStatus=1
        )


        # menu des statistiques :
        self.statistics = StatisticsMenu(self.screen, self.player, self.airportManager)

        self.cursor_image = pygame.image.load("../assets/images/cursor.png")

        self.cursor_image = pygame.transform.scale(self.cursor_image, (32, 32))  
        pygame.mouse.set_visible(False)



        self.pause = False
        

    def get_width(self):
        return utils.MAP_WIDTH
    
    def get_height(self):
        return utils.MAP_HEIGHT
    
    def get_last_click(self):
        return self.last_click_co
    
    
    def handle_events(self):
        """
        traite tous les event pygame : toutes les entrers clavier et souris du joueur
        """
        # on recupere la position de la souris sur l'ecran
        mouse_pos = pygame.mouse.get_pos()
        # et sur la carte
        mouse_in_world_pos = self.map.screen_co_to_map_co(mouse_pos)

        

        # si il n'y a pas de menu d'affiché
        if not self.isHudShow and self.last_hover_check >= utils.HOVER_CHECK_DELAY: 
            # on verifie si un pays est hover

            self.check_if_country_is_hover(mouse_in_world_pos, mouse_pos)
            self.check_if_airport_is_hover(mouse_in_world_pos, mouse_pos)

            self.last_hover_check=0
        else:
            self.last_hover_check+= self.screen.get_delta_time()


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # systeme de zoom
            elif event.type == pygame.MOUSEWHEEL and not self.isHudShow:
                if event.y > 0:  # Molette vers le haut
                    self.map.zoom_in()
                elif event.y < 0:  # Molette vers le bas
                    self.map.zoom_out()

            # quand la souris ce deplace
            elif event.type == pygame.MOUSEMOTION and not self.isHudShow:
                if self.dragging: # si self.dragging est a true, ca veut dire que le clique droit est appuyé
                    mouse_pos = mouse_pos
                    dx = self.last_mouse_pos[0] - mouse_pos[0]
                    dy = self.last_mouse_pos[1] - mouse_pos[1]
                    self.map.translation_move_map(dx, dy)
                    self.last_mouse_pos=mouse_pos 

                # si on a une route temporaire d'affiche alors on l'actualisz
                if self.temporary_route:
                    self.temporary_route.update_final_point(mouse_in_world_pos)


            # si on relache le bouton
            elif event.type == pygame.MOUSEBUTTONUP and not self.isHudShow:
                if event.button == 3: # self.dragging = False car le bouton droit n'est plus appuyé
                    self.dragging = False
                

                if event.button == 1:
                    self.last_click_co = mouse_pos
                    """temportaire"""
                    # affiche la où on clique sur la carte
                    #v= GreatCircle.cartesian_map_co_to_spherical_co(mouse_in_world_pos[0], mouse_in_world_pos[1])
                    #print(f"{v[1]};{v[0]}")

                    ############


                    # on gere si on clique sur la notification
                    if self.notification:
                        self.notification.handle_click(mouse_pos)

                    if self.statistics:
                        isSkipNotificationButtonClicked = True if self.notification and self.notification.detect_hover(mouse_pos) else False
                        self.statistics.handle_click(isSkipNotificationButtonClicked, mouse_pos)
                        

                    # on verifie si on a cliqué sur un pays
                    country = self.check_if_country_is_clicked(mouse_in_world_pos, mouse_pos)
                    if country and not self.isHudShow and not self.temporary_route:  # si c'est le cas
                        # si on a une rotue temporaire et qu'on la relache sur un pays, ca nous ouvre le menu, il ne faut pas
                        if country.getIsBuy() == False: # c'est c'est un pays pas encore acheté
                            # alors on affiche son menu d'achat

                            self.country_menu = CountryMenu(self.screen, country, self.player)
                            self.isHudShow = True
                            self.country_menu.setShow(True)

                    # on verifie si on a cliqu" sur un aeroport
                    airportSelected = self.check_if_airport_is_clicked(mouse_in_world_pos, mouse_pos)
                    
                    
                    if self.statistics.getAnimationStatus()!=-1:
                        if airportSelected and not self.isHudShow: # si c'est le cas, on affiche son menu
                            self.airport_menu = AirportMenu(self.screen, airportSelected, self.player)
                            self.airport_menu.show = True
                            self.isHudShow = True

                    # on verifie si on a cliqué sur une route
                    routeSelected = self.check_if_flightroute_is_clicked(mouse_in_world_pos, mouse_pos)
                    if routeSelected and not self.isHudShow: #on peut pas selectionné une route
                        # si c'est le cas, on affiche le menu de cette route
                        self.route_menu = RouteMenu(self.screen, self.map, routeSelected, isShow=True, wasBuy=True, player=self.player)
                        self.isHudShow = True
                    

                    if self.temporary_route: # si on a une route temporaire d'afficher
                        # alors on la supprime
                        self.map.group.remove(self.temporary_route)
                        self.temporary_route = None
                        # si on est sur un aeroport alors ca veut dire qu'on veut peut etre creer une route permanente
                        if airportSelected and self.selected_first_airport:
                            # dans ce cas la, on verifie si l'aeroport de depart est le meme que l'aeroport de fin
                            if airportSelected != self.selected_first_airport:
                                # si ils sont differents, alors on verifie que cette route n'existe pas
                                if self.not_already_route_exist(self.selected_first_airport.name, airportSelected.name):
                                    # on creer la route
                                    self.routeASave = FlightRoute((self.selected_first_airport.getName()+airportSelected.getName()),self.selected_first_airport, airportSelected, None, is_temp=False)
                                    # on enregistre plus la route dès maintenant car il faut que le joueur achete la route
                                    self.map.group.add(self.routeASave, layer=2) # pour la laisser afficher quand meme

                                    self.airport_menu = None # au moment ou on crée la route, on ne veut pas que la box de l'aeroport s'affiche
                                    #
                                    # A FAIRE
                                    # CE TYPE DE MORCEAU DE CODE EST BEAUCOUP DUPLIQUER, IL FAUDRAIT LE METTRE SOUS FORME DE FONCTION
                                    #
                                    # et on affiche le menu de la route pour pouvoir l'acheter definitivement, si elle n'est pas acheté, il faut la supprimer
                                    self.isHudShow = True
                                    self.route_menu = RouteMenu(self.screen, self.map,self.routeASave, isShow=True, wasBuy=False, player=self.player)



                                self.selected_first_airport = None

                        self.selected_first_airport = None

            # quand on appuye sur un bouton
            elif event.type == pygame.MOUSEBUTTONDOWN and not self.isHudShow:
                if event.button == 3: # si c'est le bouton droit
                    self.dragging = True
                    self.last_mouse_pos = mouse_pos

                    if self.temporary_route: # si on a une route temporaire d'activé, alors on l'enlève
                        self.map.group.remove(self.temporary_route)
                        self.temporary_route = None
                        self.selected_first_airport = None


                # si c'est le clique gauche
                if event.button == 1:
                    # on verifie si on est sur un aeroprot
                    airportSelected = self.check_if_airport_is_clicked(mouse_in_world_pos, mouse_pos)
                    if airportSelected:
                        # si c'est le cas, peut etre qu'on veut creer une nouvelle ligne donc on verifie si c'est pas deja le cas
                        if not self.selected_first_airport: 
                            self.selected_first_airport = airportSelected
                            # puis on creer une ligne temporaire qui relie cet aeroport a la souris
                            self.temporary_route = FlightRoute(None, self.selected_first_airport,None, mouse_in_world_pos, is_temp=True)
                            self.map.group.add(self.temporary_route, layer=2)

                    # on verifie si on a cliqué sur une route
                    #routeSelected = self.check_if_flightroute_is_clicked(mouse_in_world_pos)
                    #if routeSelected and not self.temporary_route: #on peut pas selectionné une route
                    #    print(f"une route a ete selectionné {routeSelected.start_airport.name}, {routeSelected.end_airport.name}")        


            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    if self.notification and self.notification.getType() == "tuto":
                        if self.notification.getPage() ==7:
                            self.notification.incrementPage()

                    date = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"screenshot_{date}"
                    self.map.screen_capture(f"../capture/screenshot/{filename}.png")
                if event.key == pygame.K_SPACE:
                    self.pause = not self.pause
                    #result = self.menu.pause_menu()
                    #if result == "menu":
                    #    self.running = False
                    #    self.run()
                if event.key == pygame.K_ESCAPE:
                    # Gestion de plane_menu
                    if self.isHudShow:
                        if self.plane_menu:
                            self.plane_menu = None
                            if self.route_menu:
                                self.route_menu.setShow(True)  # On réaffiche le menu route
                        # Gestion de route_menu
                        elif self.route_menu:
                            self.route_menu.setShow(False)
                            if not self.route_menu.wasBuy and self.routeASave:  
                                self.map.group.remove(self.routeASave)
                                self.routeASave = None
                            self.route_menu = None
                            self.isHudShow = False
                            #
                            # bug ici, verifier si la route a ete acheté et si c'est pas le cas, supprimer la route
                            # # ligne environ 137/145
                        # Gestion de airport_menu
                        elif self.airport_menu:
                            self.airport_menu = None
                            self.isHudShow = False

                        elif self.country_menu:
                            self.country_menu = None
                            self.isHudShow = False
                    else:
                        self.pause = not self.pause

                if event.key == pygame.K_RETURN:
                    # acheter une ligne avec la touche entrer
                    if self.route_menu and self.route_menu.show == True:
                        if not self.route_menu.wasBuy:
                            self.route_menu.wasBuy = True
                        if self.route_menu.wasBuy and not self.route_menu.wantBuyNewPlane and 0<self.route_menu.route.getNumberOfPlanes()<5: # on verifie que toutes les lignes n'ont pas été acheté
                            self.route_menu.wantBuyNewPlane = True
                        if self.route_menu.wasBuy and self.route_menu.show == True and self.routeASave != None: # pour acheter notre 1ère ligne
                            if self.player.depense(self.routeASave.getPrice()):
                                self.save_route()
                        if self.route_menu.wasBuy and self.route_menu.wantBuyNewPlane:
                            if self.player.depense(self.route_menu.plane_price[self.route_menu.route.getNumberOfPlanes()+1]):
                                route = self.route_menu.route
                                id = str(route.start_airport.getName())+str(route.end_airport.getName())+str(len(route.getPlanes())+1)
                                plane = Plane(id, route, screen=self.screen, player=self.player)
                                self.map.group.add(plane, layer=4)
                                self.route_menu.wantBuyNewPlane = False
                        elif self.route_menu.route.getNumberOfPlanes() == 5:
                            self.route_menu  = None
                            self.isHudShow = False
                        
                        # améliorer un avion avec entrer
                    if self.plane_menu and self.plane_menu.show == True:
                        if self.plane_menu.plane.getLevelMax() == self.plane_menu.plane.getLevel(): #verifie si l'avion est deja level max
                            self.plane_menu = None
                            self.isHudShow = False
                        elif self.plane_menu.plane.getLevel() < 6 :
                            if self.player.depense(self.plane_menu.plane.get_upgrade_price(self.plane_menu.plane.getLevel()+1)):
                                self.plane_menu.plane.upgrade()
                                self.plane_menu.plane.setprogress_per_second(self.plane_menu.plane.calculate_progress_per_second())
                                if self.plane_menu.plane.getLevel() == 6:
                                    self.player.win_gemme(5)
                        elif self.plane_menu.plane.getLevel() ==6 :
                            if self.player.loose_gemme(100):
                                self.plane_menu.plane.upgrade()
                                self.plane_menu.plane.setprogress_per_second(self.plane_menu.plane.calculate_progress_per_second())

                        #améliorer un aéroport avec entrer
                    if self.airport_menu and self.airport_menu.show == True:
                        if self.airport_menu.airport.getLevel() < self.airport_menu.airport.getLevelMax():
                            if self.player.depense(self.airport_menu.airport.upgrade_price[self.airport_menu.airport.getLevel()+1]):
                                self.airport_menu.airport.upgrade()
                        else:
                            self.airport_menu = None
                            self.isHudShow = False

                        # achète un pays avec entrer
                    if self.country_menu and self.country_menu.show == True:
                        self.country_menu.onBuy()
                        if self.country_menu.getShow() == False:
                            self.country_menu = None
                            self.isHudShow = False


                    # il y a un troisieme bug, voir sur taiga

                                    
            #
            #
            # SI ON A UN HUD D'AFFICHE
            # 
            #
            elif event.type == pygame.MOUSEWHEEL and self.isHudShow:
                if self.airport_menu:
                    # quand on est sur la deuxieme page du menu airport, il y a la possibilité de scroll sur la page
                    if self.airport_menu.getOnglet() == 2:
                        if event.y > 0:  # Molette vers le haut
                            self.airport_menu.decreasePage()
                        elif event.y < 0:  # Molette vers le bas
                            self.airport_menu.increasePage()

            elif event.type == pygame.MOUSEBUTTONDOWN and self.isHudShow:
                if self.airport_menu:
                    if self.airport_menu.getOnglet() == 2:# verification si on appuye sur les fleches haut et bas de la barre de scroll
                        self.airport_menu.handle_button_press(mouse_pos)

            elif event.type == pygame.MOUSEMOTION and self.isHudShow:
                #    
                if self.airport_menu:
                    # si on est sur le bouton 2 et qu'on a cliqué sur la barre de navigation/scroll
                    if self.airport_menu.getOnglet() == 2 and self.airport_menu.getIsScrollButtonClicked():
                        self.airport_menu.moveScrollIcon(mouse_pos)


            elif event.type == pygame.MOUSEBUTTONUP and self.isHudShow:
                #
                # A FAIRE : 
                # POSSIBLEMENT OPTIMISABLE AVEC UNE CLASSE PARENT / ENFANT
                #
                # si on appuie et qu'on est dans un menu
                if event.button == 1:

                    if self.notification: # les notifs sont toujours utilisables meme quand il y a un menu, pour le skip par exemple
                        self.notification.handle_click(mouse_pos)


                    # si on est dans le menu aeroport
                    if self.airport_menu:
                        # on regarde quelle action a ete faite
                        self.airport_menu.handle_button(mouse_pos)
                        if self.airport_menu.show == False:
                            # si on appuie sur une route de l'onglet 2
                            if self.airport_menu.getOnglet() == 2:
                                if self.airport_menu.getShowRouteHUD() != None:
                                    # alors on affiche son menu
                                    self.route_menu = RouteMenu(self.screen, self.map, self.airport_menu.getShowRouteHUD(), isShow=True, wasBuy=True, player = self.player)

                            self.airport_menu = None

                            if not self.route_menu: 
                                self.isHudShow = False # pas a false a tous les coups dcp

                    # si on est dans le menu d'un pays
                    elif self.country_menu:
                        self.country_menu.handle_button(mouse_pos)
                        if self.country_menu.getShow() == False:
                            self.country_menu = None
                            self.isHudShow = False


                    # dans celui d'une route
                    elif self.route_menu and not self.plane_menu:
                        self.route_menu.handle_button(mouse_pos)
                        
                        # si on achete la route
                        if self.route_menu.wasBuy and self.route_menu.show == True and self.routeASave != None:
                            self.save_route()

                        
                        if self.route_menu.show == False and self.route_menu.showPlaneHUD == None: # on veut que si on a un avion de selectionné, alors on cache juste l'interface et on la supprime pas pour une question d'UX
                            self.isHudShow = False
                            if not self.route_menu.wasBuy: # si on a un clique de detecté et donc que la route est toujours pas acheté, alors il faut la supprimer
                                self.map.group.remove(self.routeASave)
                                self.routeASave = None
                            self.route_menu = None
                        
                        # si on a cliqué sur un avion, on affiche son menu
                        elif self.route_menu.showPlaneHUD:
                            plane = self.route_menu.showPlaneHUD
                            self.plane_menu = PlaneMenu(screen=self.screen, plane=plane, isShow=True, player=self.player)
                            self.route_menu.showPlaneHUD = None

                    # si on est dans un menu d'avion
                    elif self.plane_menu:
                        self.plane_menu.handle_button(mouse_pos)

                        if self.plane_menu.show == False:
                            if self.route_menu.show == None: # ca ne devrait pas arrivé car si on affiche un avion, on veut que l'hud de la route soit caché en arriere plan pour etre ré affiché juste apres quand l'hud de l'avion disparaitra mais on sait jamais
                                self.isHudShow = False 
                                self.plane_menu = None
                            else:
                                self.plane_menu = None
                                self.route_menu.setShow(True) # on r'affiche le menu de la route

        if not self.isHudShow:
            self.map.translate_map_with_mouse_pos(mouse_pos) # pour savoir si la souris est en haut/bas/gauche/droite
            self.map.shift_arrow_key() # si on appuie sur les fleches directionnel, ca fait comme la fonction juste avant

    def airport_is_full(self):
        #met tous les aéroports plein dans une liste
        for obj in self.map.group.sprites():
            if isinstance(obj, Airport):
                if obj.population >= obj.capacity[obj.level]:
                    if obj not in self.airportFull:
                        self.airportFull.append(obj)
                else:
                    if obj in self.airportFull:
                        self.airportFull.remove(obj)

        #print(len(self.airportFull))
        #for airport in self.airportFull:
            #if airport.population < airport.capacity[airport.level]:
               # self.airportFull.remove(airport)

        if self.airportFull and (not self.notification or self.notification.getType() == "tuto") and self.timer >= 2:
            self.player.depense(50000)
            airport = random.choice(self.airportFull)
            animStat = 1 if not self.statistics.getShow() else 3
            self.notification = Notification(self.screen,
            "airport_full", [{"Titre": "Aéroport plein", "Texte": f"L'aéroport {airport.name} est plein \nPensez à l'améliorer !\nVous eccopez de 50000$ de pénalité", "Suivant": True}], animStat, airport, self.map)

    def save_route(self):
        final_route = self.routeASave
        # on ajoute la route
        self.map.group.add(final_route, layer=2)
        self.airportManager.addRoute(final_route)

        # et on crée l'avion et on l'ajoute aussi
        id = str(final_route.start_airport.getName())+str(final_route.end_airport.getName())+str(len(final_route.getPlanes())+1)
        plane = Plane(id, final_route, screen=self.screen, player=self.player)
        
        self.map.group.add(plane, layer=4)

        self.routeASave = None

    def check_if_airport_is_clicked(self, mouse_in_world_pos, mouse_pos):
        """
        verifie si un aeroport a ete cliqué
        """
        if self.notification and self.notification.detect_hover(mouse_pos): # a condition que le joueur ne soit pas sur la notif
            return False
        if self.statistics.detect_hover(mouse_pos):
            return False
        
        
        for airport in self.hoverCountry.getAirports():
            if airport.getRect().collidepoint(mouse_in_world_pos):
                return airport
       
        # on garde quand meme la deuxieme comme mesure de secours car certains aeroports sont frontaliers avec d'autres
        # par exemple geneve, un bout est en france donc on peut cliquer sur geneve, le tout en etant sur hoverCountry = france
        # de plus, les detourages ne sont pas parfais donc on sait jamais
        for obj in self.map.group.sprites():
            if isinstance(obj, Airport):
                if obj.rect.collidepoint(mouse_in_world_pos):
                    return obj    
        return False
                
    def check_if_flightroute_is_clicked(self, mouse_in_world_pos, mouse_pos):
        """
        verifie si une route a ete cliqué
        """
        # les routes sont sur le layer 2
        if self.notification and self.notification.detect_hover(mouse_pos): # a condition que le joueur ne soit pas sur la notif
            return False
        if self.statistics.detect_hover(mouse_pos):
            return False

        
        for obj in self.map.group.get_sprites_from_layer(2):
            if isinstance(obj, FlightRoute):
                # 2 est la sensibilité de la detection car la ligne est fine
                if obj.is_select_point_near_from_route(mouse_in_world_pos, 2):
                    return obj
                
        return False
    
    def check_if_country_is_clicked(self, mouse_in_world_pos, mouse_pos):
        map_x, map_y = mouse_in_world_pos

        if self.notification and self.notification.detect_hover(mouse_pos): # a condition que le joueur ne soit pas sur la notif
            return False
        if self.statistics.detect_hover(mouse_pos):
            return False
        if self.statistics.getAnimationStatus()==-1:
            return False

        for country in self.map.countries:
            polygon = country.getPolygon()
           
            if self.point_in_polygon(map_x, map_y, polygon): # peux etre faudrait il mettre cette fonction en interne dans polygon
                #print(country.getName())
                return country

        return None
    
    def check_if_country_is_hover(self, mouse_in_world_pos, mouse_pos):
        map_x, map_y = mouse_in_world_pos

        if self.notification and self.notification.detect_hover(mouse_pos): # a condition que le joueur ne soit pas sur la notif
            return False
        if self.statistics.detect_hover(mouse_pos):
            return False
        

        for country in self.map.countries:
            polygon = country.getPolygon()
            if self.point_in_polygon(map_x, map_y, polygon): # peux etre faudrait il mettre cette fonction en interne dans polygon
                country.setIsHover(True)
                self.hoverCountry = country
            else:
                country.setIsHover(False)

    def check_if_airport_is_hover(self, mouse_in_world_pos, mouse_pos):
        # on ne veut pas cliquer sur on survole le HUD (en particulier ici le systeme de notification)
        if self.notification and self.notification.detect_hover(mouse_pos): # a condition que le joueur ne soit pas sur la notif
            return False
        if self.statistics.detect_hover(mouse_pos):
            return False

        for airport in self.map.group.sprites():
            if isinstance(airport, Airport):
                if airport.rect.collidepoint(mouse_in_world_pos):
                    #print(airport.getName())
                    airport.setHover(True)

    
    def point_in_polygon(self, x, y, polygon):
        # on a trouvé cet algorithme sur internet
        n = len(polygon)
        inside = False
        p1x, p1y = polygon[0] # coordonné du premier point
        for i in range(n + 1): # n arrete au total mais n+1 car on veut boucler

            p2x, p2y = polygon[i % n]  # on utilise %n pour boucler au premier point quand on arrive au bout, pour bouclle
            if y > min(p1y, p2y):
                if y <= max(p1y, p2y):
                    # avec ces deux if, on verifie si notre souris se situe entre les deux points dans les x
                    if x <= max(p1x, p2x):
                        # Le rayon part de (x, y) vers la droite (c'est-à-dire vers x croissant). Une intersection ne peut se produire que si l'arête est à droite du point (ou inclut le point en x). Cette condition élimine les arêtes qui sont entièrement à gauche de x
                        
                        if p1y != p2y:  # Éviter la division par zéro
                            # calcul la co x (xinters) ou le rayon horizontal a Y croise l'arête
                            # on calcul simplement le point d'intersection
                            # pente  arête = (p2x - p1x) / (p2y - p1y)
                            # eq de la droite = x = p1x + (y - p1y) * (p2x - p1x) / (p2y - p1y)
                            #pn substitue y pour obtenir xinters
                            xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x

                        if p1x == p2x or x <= xinters:
                            #si p1x == p2x, l'arête est verticale, et le rayon croise l'arête si y est dans l'intervalle (déjà vérifié). Une arête verticale est un cas spécial où xinters n'est pas défini, mais l'intersection est garantie à p1x.
                            #si x <= xinters, le point est à gauche ou sur le point d'intersection, donc le rayon croise l'arête.
                            inside = not inside
                            #chaque intersection change l'état du point (de l'intérieur à l'extérieur ou vice-versa). C'est le fonctionnement de l'algo ray-casting.
            p1x, p1y = p2x, p2y
        return inside

    def not_already_route_exist(self, airport1="", airport2=""):
        for obj in self.map.group.sprites():
            if isinstance(obj, FlightRoute):
                if not obj.is_temp: # pour eviter les erreurs car si on a une route temporaire, on a pas de end_airport
                    airports = {obj.start_airport.name, obj.end_airport.name}
                    if (airport1 in airports) and (airport2 in airports):
                        return False
        return True
    
    def updateTuto(self):
        """
        Bienvenue sur FlightSim !
        Je suis votre guide pour
        cette aventure

        1. Achetez un pays

        Cliquez sur un pays pour commencer.
        Puis achetez le

        2. Développez vos aéroports

        Cliquez sur un aéroport.
        Les touristes arrivent automatiquement 
        selon sa réputation (étoiles) et son niveau.

        3. Créez une ligne de vol

        Reliez deux aéroports en cliquant sur l'un, puis sur l'autre.
        En maintenant le clique droit
        Validez pour créer votre première ligne de vol.

        4. Améliorez vos avions

        Cliquez sur une ligne de vol.
        Sélectionnez un avion.
        Cliquez sur le bouton en bas à droite pour l'améliorer.

        Bon vol dans FlightSim !
        """

        currentPage = self.notification.getPage()
        if currentPage ==2 and self.player.get_nb_country_unlock() == 1:
            self.notification.incrementPage()
        elif currentPage==3:
            if self.isHudShow and self.airport_menu:
                self.notification.incrementPage()
        elif currentPage == 4:
            if not self.isHudShow:
                self.notification.incrementPage()
        elif currentPage == 5 and self.airportManager.getNumberOfCreatedRoutes()==1:
            self.notification.incrementPage()
        elif currentPage == 6:
            # on recupere les routes et on regarde si il y a un avion de niveau 2
            for route in self.airportManager.getRoutes():
                for plane in route.getPlanes():
                    if plane.getLevel() >= 2:
                        self.notification.incrementPage()

    def besoinTutoNotifOnLoad(self):
        besoinTuto = True
        for route in self.airportManager.getRoutes():
            for plane in route.getPlanes():
                if plane.getLevel() >= 2:
                    besoinTuto = False

        if not besoinTuto:
            self.notification = Notification(self.screen, "rejoint", [
                {"Titre": "Bienvenue !",               "Suivant":True,    "Texte":"Content de vous revoir\n sur FlightSim !\n"},
                ], animationStatus=1
            )


    
    def run(self):
        #while self.running == False:
        #    action = self.menu.run()
        #    if action == "play":
        #        self.running = True
        #    if action == "quit":
        #        sys.exit()
        while self.loading == True:
            action = self.menu.loadingMenu()
            if action == "run":
                self.loading = False
                break
                
        while self.running == False and self.loading == False:
            action = self.menu.run()
            if action == "play":
                self.running = True
                self.besoinTutoNotifOnLoad()
                #print(self.loading)
            if action == "quit":
                sys.exit()


        while self.running == True and self.loading == False:
            if self.running:
                if self.pause:
                    result = self.menu.pause_menu()
                    #print(result)
                    if result == "play":
                        self.pause = False
                    elif result == "pause":
                        self.pause = True
                    elif result == "Load":
                        self.besoinTutoNotifOnLoad()
                        self.pause = False
                    elif result == "menu":
                        self.pause = False
                        self.menu.set_wantPlayGame(False)
                        self.menu.reset_animation()
                        self.menu.run()  
                    else:
                        self.pause = False

                else:
                    self.handle_events()
                    self.map.update()
                    self.player.update()
                    if self.airport_menu:
                        self.airport_menu.update()
                    if self.route_menu:
                        self.route_menu.update()
                    if self.plane_menu:
                        self.plane_menu.update()
                    if self.country_menu:
                        self.country_menu.update()

                    if self.notification:
                        self.timer = 0.0
                        self.notification.update()

                        if self.notification.getType() == "tuto":
                            self.updateTuto()

                        if self.notification.getType() == "airport_full":
                            if self.notification.getNotification_timer() >= self.notification.getDuration():
                                self.notification.animationStatus = -1 # a faire apres le merge, si les statistiques sont montrés, c'est l'animation -2

                        if not self.notification.getShow():
                                self.notification = None

                    else:
                        self.timer += self.screen.get_delta_time()/1000

                    self.airport_is_full()


                    if self.statistics:
                        self.statistics.update()

                        if self.notification:
                            if self.statistics.getAnimationStatus()==1:
                            
                                self.notification.setAnimationStatus(2)
                            if self.statistics.getAnimationStatus()==-1:
                            
                                self.notification.setAnimationStatus(-2)
                        

                mouse_pos = (pygame.mouse.get_pos()[0]-6,pygame.mouse.get_pos()[1]-6)
                self.screen.get_display().blit(self.cursor_image, mouse_pos)

                self.screen.update()

            else:
                sys.quit()
