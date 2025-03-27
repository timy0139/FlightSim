from screen import Screen
from map import Map
import pygame
from airport import Airport
from flightroute import FlightRoute

class Game:
    def __init__(self):
        self.running = True
        self.screen = Screen()
        self.map = Map(self.screen)
        self.dragging = False
        self.last_mouse_pos = (0, 0)

        self.selected_airports = []

        


    def handle_events(self):
        mouse_pos = pygame.mouse.get_pos()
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

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 3:
                    self.dragging = False


            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 3:
                    self.dragging = True
                    self.last_mouse_pos = pygame.mouse.get_pos()

                if event.button == 1:
                    airportSelected = self.check_if_airport_is_clicked(mouse_pos)
                    if airportSelected:
                        self.selected_airports.append(airportSelected)
                        print(f"Selected airport: {airportSelected.name}")
                        if len(self.selected_airports) == 2:
                            
                            start_airport = self.selected_airports[0]
                            end_airport = self.selected_airports[1]
                            # Use map dimensions instead of screen size
                            map_width = self.map.tmx_data.width * self.map.tmx_data.tilewidth
                            map_height = self.map.tmx_data.height * self.map.tmx_data.tileheight
                            flight_route = FlightRoute(start_airport, end_airport, map_width, map_height)
                            self.map.group.add(flight_route)
                            self.selected_airports = []

        
        self.map.translate_map_with_mouse_pos(mouse_pos)

    def check_if_airport_is_clicked(self, mouse_pos):
        camera_pos = self.map.group.view.topleft

        world_co_x = camera_pos[0] + (mouse_pos[0]/self.map.zoom_level)
        world_co_y = camera_pos[1] + (mouse_pos[1]/self.map.zoom_level)

        equivalent_screen_point_in_world_co = (world_co_x, world_co_y)

        for obj in self.map.group.sprites():
            if isinstance(obj, Airport):
                if obj.rect.collidepoint(equivalent_screen_point_in_world_co):
                    return obj
    

    def run(self):
        while self.running:
            self.handle_events()
            self.map.update()
            self.screen.update()