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
from country import Country
from player import Player
from greatcircle import GreatCircle

class Game:
    def __init__(self):
        self.running = False
        self.screen = Screen()
        self.player:Player = Player(self.screen)
        self.menu = Menu(self.screen)
        self.countries = [] # la liste des pays

        self.airportManager = AirportManager()

        self.map = Map(self.screen, self.airportManager)

        self.dragging = False
        self.last_mouse_pos = (0, 0)


        self.selected_first_airport = None  
        self.temporary_route = None

        self.airport_menu:AirportMenu|None = None
        self.route_menu:RouteMenu|None = None
        self.plane_menu:PlaneMenu|None = None
        self.country_menu:CountryMenu|None = None
        self.isHudShow = False

        
                            

    def get_width(self):
        return self.map_width
    
    def get_height(self):
        return self.map_height
    
    
    def handle_events(self):
        """
        traite tous les event pygame : toutes les entrers clavier et souris du joueur
        """
        mouse_pos = pygame.mouse.get_pos()
        mouse_in_world_pos = self.map.screen_co_to_map_co(mouse_pos)

        if not self.isHudShow:
            self.check_if_country_is_hover(mouse_in_world_pos)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # systeme de zoom
            elif event.type == pygame.MOUSEWHEEL and not self.isHudShow:
                if event.y > 0:  # Molette vers le haut
                    self.map.zoom_in()
                elif event.y < 0:  # Molette vers le bas
                    self.map.zoom_out()

            elif event.type == pygame.MOUSEMOTION and not self.isHudShow:
                if self.dragging:
                    mouse_pos = mouse_pos
                    dx = self.last_mouse_pos[0] - mouse_pos[0]
                    dy = self.last_mouse_pos[1] - mouse_pos[1]
                    self.map.translation_move_map(dx, dy)
                    self.last_mouse_pos=mouse_pos 

                if self.temporary_route:
                    self.temporary_route.update_final_point(mouse_in_world_pos)


            elif event.type == pygame.MOUSEBUTTONUP and not self.isHudShow:
                if event.button == 3:
                    self.dragging = False
                
                if event.button == 1:
                    """temportaire"""
                    v= GreatCircle.cartesian_map_co_to_spherical_co(mouse_in_world_pos[0], mouse_in_world_pos[1])
                    print(f"{v[1]};{v[0]}")
                    ############

                    country = self.check_if_country_is_clicked(mouse_in_world_pos)
                    if country and not self.isHudShow and not self.temporary_route: 
                        # si on a une route temporaire et qu'on la relache sur un pays, ca nous ouvre le menu, il ne faut pas
                        if country.getIsBuy() == False:
                            self.country_menu = CountryMenu(self.screen, country, self.player)
                            self.isHudShow = True
                            self.country_menu.setShow(True)


                    airportSelected = self.check_if_airport_is_clicked(mouse_in_world_pos)
                    if airportSelected and not self.isHudShow:
                        self.airport_menu = AirportMenu(self.screen, airportSelected, self.player)
                        self.airport_menu.show = True
                        self.isHudShow = True

                    routeSelected = self.check_if_flightroute_is_clicked(mouse_in_world_pos)
                    if routeSelected and not self.isHudShow: #on peut pas selectionné une route

                        self.route_menu = RouteMenu(self.screen, self.map, routeSelected, isShow=True, wasBuy=True, player=self.player)
                        self.isHudShow = True
                    

                    if self.temporary_route:
                        self.map.group.remove(self.temporary_route)
                        self.temporary_route = None

                        if airportSelected and self.selected_first_airport:

                            if airportSelected != self.selected_first_airport:

                                self.map.group.remove(self.temporary_route)
                                self.temporary_route = None

                                if self.not_already_route_exist(self.selected_first_airport.name, airportSelected.name):
                                    self.routeASave = [FlightRoute(self.selected_first_airport, airportSelected, None, is_temp=False), airportSelected]
                                    # on enregistre plus la route dès maintenant car il faut que le joueur achete la route
                                    self.map.group.add(self.routeASave[0], layer=3) # pour la laisser afficher quand meme

                                    self.airport_menu = None # au moment ou on crée la route, on ne veut pas que la box de l'aeroport s'affiche
                                    #
                                    # A FAIRE
                                    # CE TYPE DE MORCEAU DE CODE EST BEAUCOUP DUPLIQUER, IL FAUDRAIT LE METTRE SOUS FORME DE FONCTION
                                    #
                                    self.isHudShow = True
                                    self.route_menu = RouteMenu(self.screen, self.map,self.routeASave[0], isShow=True, wasBuy=False, player=self.player)



                                self.selected_first_airport = None

                        self.selected_first_airport = None

            elif event.type == pygame.MOUSEBUTTONDOWN and not self.isHudShow:
                if event.button == 3:
                    self.dragging = True
                    self.last_mouse_pos = mouse_pos

                    if self.temporary_route:
                        self.map.group.remove(self.temporary_route)
                        self.temporary_route = None
                        self.selected_first_airport = None



                if event.button == 1:
                    airportSelected = self.check_if_airport_is_clicked(mouse_in_world_pos)
                    if airportSelected:
                        if not self.selected_first_airport: 
                            self.selected_first_airport = airportSelected

                            self.temporary_route = FlightRoute(self.selected_first_airport,None, mouse_in_world_pos, is_temp=True)
                            self.map.group.add(self.temporary_route, layer=3)

                    routeSelected = self.check_if_flightroute_is_clicked(mouse_in_world_pos)
                    if routeSelected and not self.temporary_route: #on peut pas selectionné une route
                        print(f"une route a ete selectionné {routeSelected.start_airport.name}, {routeSelected.end_airport.name}")        

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    result = self.menu.pause_menu()
                    if result == "menu":
                        self.running = False
                        self.run()
                if event.key == pygame.K_ESCAPE:
                    # Gestion de plane_menu
                    if self.plane_menu:
                        self.plane_menu = None
                        if self.route_menu:
                            self.route_menu.setShow(True)  # On réaffiche le menu route
                    # Gestion de route_menu
                    elif self.route_menu:
                        self.route_menu.setShow(False)
                        if not self.route_menu.wasBuy and self.routeASave:  
                            self.map.group.remove(self.routeASave[0])
                            self.routeASave = None
                        self.route_menu = None
                        self.isHudShow = False
                    # Gestion de airport_menu
                    elif self.airport_menu:
                        self.airport_menu = None
                        self.isHudShow = False

                if event.key == pygame.K_RETURN:
                    if self.route_menu and self.route_menu.show == True:
                        if not self.route_menu.wasBuy:
                            self.route_menu.wasBuy = True
                        if self.route_menu.wasBuy and not self.route_menu.wantBuyNewPlane and 0<self.route_menu.route.getNumberOfPlanes()<5:
                            self.route_menu.wantBuyNewPlane = True
                        if self.route_menu.wasBuy and self.route_menu.show == True and self.routeASave != None:
                            if self.player.depense(self.route_menu.plane_price[self.route_menu.route.getNumberOfPlanes()+1]):
                                self.save_route()
                        if self.route_menu.wasBuy and self.route_menu.wantBuyNewPlane:
                            if self.player.depense(self.route_menu.plane_price[self.route_menu.route.getNumberOfPlanes()+1]):
                                plane = Plane(self.route_menu.route, screen=self.screen, player=self.player)
                                self.map.group.add(plane, layer=4)
                                self.route_menu.wantBuyNewPlane = False
                        elif self.route_menu.route.getNumberOfPlanes() == 5:
                            self.route_menu  = None
                            self.isHudShow = False
                        
                    if self.plane_menu and self.plane_menu.show == True:
                        if self.plane_menu.plane.getLevel() < self.plane_menu.plane.getLevelMax():
                            if self.player.depense(self.plane_menu.plane.get_upgrade_price(self.plane_menu.plane.getLevel()+1)):
                                self.plane_menu.plane.upgrade()
                                self.plane_menu.plane.setprogress_per_second(self.plane_menu.plane.calculate_progress_per_second())
                        else:
                            self.plane_menu = None
                            self.isHudShow = False

                    if self.airport_menu and self.airport_menu.show == True:
                        if self.airport_menu.airport.getLevel() < self.airport_menu.airport.getLevelMax():
                            if self.player.depense(self.airport_menu.airport.upgrade_price[self.airport_menu.airport.getLevel()+1]):
                                self.airport_menu.airport.upgrade()
                        else:
                            self.airport_menu = None
                            self.isHudShow = False

                    if self.country_menu and self.country_menu.show == True:
                        self.country_menu.onBuy()
                        if self.country_menu.getShow() == False:
                            self.country_menu = None
                            self.isHudShow = False

                                    
            #
            #
            # SI ON A UN HUD D'AFFICHE
            # 
            #
            elif event.type == pygame.MOUSEWHEEL and self.isHudShow:
                if self.airport_menu:
                    if self.airport_menu.getOnglet() == 2:
                        if event.y > 0:  # Molette vers le haut
                            self.airport_menu.decreasePage()
                        elif event.y < 0:  # Molette vers le bas
                            self.airport_menu.increasePage()

            elif event.type == pygame.MOUSEBUTTONDOWN and self.isHudShow:
                if self.airport_menu:
                    if self.airport_menu.getOnglet() == 2:
                        self.airport_menu.handle_button_press(mouse_pos)

            elif event.type == pygame.MOUSEMOTION and self.isHudShow:
        
                #    
                if self.airport_menu:
                    if self.airport_menu.getOnglet() == 2 and self.airport_menu.getIsScrollButtonClicked():
                        self.airport_menu.moveScrollIcon(mouse_pos)


            elif event.type == pygame.MOUSEBUTTONUP and self.isHudShow:
                #
                # A FAIRE : 
                # POSSIBLEMENT OPTIMISABLE AVEC UNE CLASSE PARENT / ENFANT
                #
                if event.button == 1:
                    if self.airport_menu:
                        self.airport_menu.handle_button(mouse_pos)
                        if self.airport_menu.show == False:
                            
                            if self.airport_menu.getOnglet() == 2:
                                if self.airport_menu.getShowRouteHUD() != None:
                                    self.route_menu = RouteMenu(self.screen, self.map, self.airport_menu.getShowRouteHUD(), isShow=True, wasBuy=True, player = self.player)

                            self.airport_menu = None

                            if not self.route_menu: 
                                self.isHudShow = False # pas a false a tous les coups dcp

                    elif self.country_menu:
                        self.country_menu.handle_button(mouse_pos)
                        if self.country_menu.getShow() == False:
                            self.country_menu = None
                            self.isHudShow = False



                    elif self.route_menu and not self.plane_menu:
                        self.route_menu.handle_button(mouse_pos)
                        

                        if self.route_menu.wasBuy and self.route_menu.show == True and self.routeASave != None:
                            self.save_route()

                        if self.route_menu.show == False and self.route_menu.showPlaneHUD == None: # on veut que si on a un avion de selectionné, alors on cache juste l'interface et on la supprime pas pour une question d'UX
                        
                            self.isHudShow = False
                            if not self.route_menu.wasBuy: # si on a un clique de detecté et donc que la route est toujours pas acheté, alors il faut la supprimer
                                self.map.group.remove(self.routeASave[0])
                                self.routeASave = None
                            self.route_menu = None
                        
                        elif self.route_menu.showPlaneHUD:
                            plane = self.route_menu.showPlaneHUD
                            self.plane_menu = PlaneMenu(screen=self.screen, plane=plane, isShow=True, player=self.player)
                            self.route_menu.showPlaneHUD = None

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
            self.map.shift_arrow_key()



    def save_route(self):
        final_route = self.routeASave[0]
        self.map.group.add(final_route, layer=3)
        self.airportManager.addRoute(final_route)
        #routeASave = [route, airport]
        self.routeASave[1].addRoute(final_route)


        plane = Plane(final_route, screen=self.screen, player=self.player)
        #final_route.addPlane(plane) Pas besoin, s'ajoute automatiquement dans plane.py
        self.map.group.add(plane, layer=3)

        self.routeASave = None

        
    def check_if_airport_is_clicked(self, mouse_in_world_pos):
        """
        verifie si un aeroport a ete cliqué
        """
        for obj in self.map.group.sprites():
            if isinstance(obj, Airport):
                if obj.rect.collidepoint(mouse_in_world_pos):
                    return obj
                
        return False
                
    def check_if_flightroute_is_clicked(self, mouse_in_world_pos):
        """
        verifie si une route a ete cliqué
        """
        for obj in self.map.group.sprites():
            if isinstance(obj, FlightRoute):
                if obj.is_select_point_near_from_route(mouse_in_world_pos, 2):
                    return obj
                
        return False
    
    def check_if_country_is_clicked(self, mouse_in_world_pos):
        map_x, map_y = mouse_in_world_pos

        for country in self.map.countries:
            polygon = country.getPolygon()
           
            if self.point_in_polygon(map_x, map_y, polygon): # peux etre faudrait il mettre cette fonction en interne dans polygon
                #print(country.getName())
                return country

        return None
    
    def check_if_country_is_hover(self, mouse_in_world_pos):
        map_x, map_y = mouse_in_world_pos
        for country in self.map.countries:
            polygon = country.getPolygon()
            if self.point_in_polygon(map_x, map_y, polygon): # peux etre faudrait il mettre cette fonction en interne dans polygon
                country.setIsHover(True)
            else:
                country.setIsHover(False)
            
    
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
    
    def run(self):
        while self.running == False:
            action = self.menu.run()
            if action == "play":
                self.running = True
            if action == "quit":
                sys.quit()

        while self.running == True:
            if self.running:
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

                self.screen.update()

            else:
                sys.quit()

                


