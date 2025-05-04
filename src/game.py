from screen import Screen
from map import Map
from menu import Menu
import sys
import pygame
from airport import Airport
from flightroute import FlightRoute

class Game:
    def __init__(self):
        self.running = False
        self.screen = Screen()
        self.menu = Menu(self.screen)
        self.map = Map(self.screen)
        self.dragging = False
        self.last_mouse_pos = (0, 0)

        self.selected_first_airport = None  
        self.temporary_route = None

        self.map_width = self.map.tmx_data.width * self.map.tmx_data.tilewidth
        self.map_height = self.map.tmx_data.height * self.map.tmx_data.tileheight
                            

    def handle_events(self):
        mouse_pos = pygame.mouse.get_pos()
        mouse_in_world_pos = self.screen_co_to_map_co(mouse_pos)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # systeme de zoom
            elif event.type == pygame.MOUSEWHEEL:
                if event.y > 0:  # Molette vers le haut
                    self.map.zoom_in()
                elif event.y < 0:  # Molette vers le bas
                    self.map.zoom_out()

            elif event.type == pygame.MOUSEMOTION:
                if self.dragging:
                    mouse_pos = pygame.mouse.get_pos()
                    dx = self.last_mouse_pos[0] - mouse_pos[0]
                    dy = self.last_mouse_pos[1] - mouse_pos[1]
                    self.map.translation_move_map(dx, dy)
                    self.last_mouse_pos=mouse_pos 

                if self.temporary_route:
                    self.temporary_route.update_final_point(mouse_in_world_pos)


            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 3:
                    self.dragging = False
                
                if event.button == 1:
                    
                    airportSelected = self.check_if_airport_is_clicked(mouse_in_world_pos)
                    if self.temporary_route:
                        self.map.group.remove(self.temporary_route)
                        self.temporary_route = None

                        if airportSelected and self.selected_first_airport:

                            if airportSelected != self.selected_first_airport:

                                self.map.group.remove(self.temporary_route)
                                self.temporary_route = None

                                final_route = FlightRoute(self.selected_first_airport, airportSelected, None, self.map_width, self.map_height, is_temp=False)
                                self.map.group.add(final_route)
                                self.selected_first_airport = None


                        self.selected_first_airport = None


            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 3:
                    self.dragging = True
                    self.last_mouse_pos = pygame.mouse.get_pos()

                    if self.temporary_route:
                        self.map.group.remove(self.temporary_route)
                        self.temporary_route = None
                        self.selected_first_airport = None



                if event.button == 1:
                    airportSelected = self.check_if_airport_is_clicked(mouse_in_world_pos)
                    if airportSelected:
                        if not self.selected_first_airport: 
                            self.selected_first_airport = airportSelected

                            self.temporary_route = FlightRoute(self.selected_first_airport,None, mouse_in_world_pos, self.map_width, self.map_height, is_temp=True)
                            self.map.group.add(self.temporary_route)


                    routeSelected = self.check_if_flightroute_is_clicked(mouse_in_world_pos)
                    if routeSelected and not self.temporary_route: #on peut pas selectionné une route
                        print(f"une route a ete selectionné {routeSelected.start_airport.name}, {routeSelected.end_airport.name}")

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    result = self.menu.pause_menu()
                    if result == "menu":
                        self.running = False
                        self.run()

        self.map.translate_map_with_mouse_pos(mouse_pos) # pour savoir si la souris est en haut/bas/gauche/droite


    def screen_co_to_map_co(self, mouse_pos):
        camera_pos = self.map.group.view.topleft

        world_co_x = camera_pos[0] + (mouse_pos[0]/self.map.zoom_level)
        world_co_y = camera_pos[1] + (mouse_pos[1]/self.map.zoom_level)

        return (world_co_x, world_co_y)

    def check_if_airport_is_clicked(self, mouse_in_world_pos):
        for obj in self.map.group.sprites():
            if isinstance(obj, Airport):
                if obj.rect.collidepoint(mouse_in_world_pos):
                    return obj
                
        return False
                
    def check_if_flightroute_is_clicked(self, mouse_in_world_pos):
        for obj in self.map.group.sprites():
            if isinstance(obj, FlightRoute):
                if obj.is_select_point_near_from_route(mouse_in_world_pos, 2):
                    return obj
                
        return False
    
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
                self.screen.update()
                self.run()
                    

            else:
                sys.quit()

                

          