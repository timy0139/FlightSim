import pygame
import pytmx
import pyscroll
from screen import Screen
from airport import Airport
from load_airports import load_airports


class Map:
    def __init__(self, screen: Screen):
        self.screen = screen
        self.tmx_data = None
        self.map_layer = None
        self.group = None 
        self.zoom_level = 2

        self.scroll_pos = [0, 0]

        self.map_height = 0
        self.map_width = 0

        self.load_map("map0")



    
    def load_map(self, map: str):
        self.tmx_data = pytmx.load_pygame(f"../assets/tiledProject/map/{map}.tmx")
        map_data = pyscroll.data.TiledMapData(self.tmx_data)
        self.map_layer = pyscroll.BufferedRenderer(map_data, self.screen.get_size())
        self.map_layer.zoom = self.zoom_level
        self.group = pyscroll.PyscrollGroup(map_layer=self.map_layer, default_layer=2)

        self.scroll_pos = [
            self.tmx_data.width * self.tmx_data.tilewidth // 2,
            self.tmx_data.height * self.tmx_data.tileheight // 2
        ]
        self.map_widht = self.tmx_data.width * self.tmx_data.tilewidth // 2
        self.map_height=   self.tmx_data.height * self.tmx_data.tileheight // 2
        self.group.center(self.scroll_pos)
        load_airports(self.group, self.map_widht, self.map_height)


    def zoom_in(self):
        self.zoom_level = min(5, self.zoom_level + 0.1)
        self.map_layer.zoom = self.zoom_level
        self.group.center(self.scroll_pos)  # Recentrer après zoom

    def zoom_out(self):
        self.zoom_level = max(1.5, self.zoom_level - 0.1)
        self.map_layer.zoom = self.zoom_level
        self.group.center(self.scroll_pos)  # Recentrer après zoom

    def translation_move_map(self, dx, dy):
        view = self.group.view

        view.x += dx / self.zoom_level
        view.y += dy / self.zoom_level
        
        self.scroll_pos = [view.centerx, view.centery]

        self.group.center((view.centerx, view.centery))

    def translate_map_with_mouse_pos(self, mouse_pos):
        if mouse_pos[0] < self.screen.display.get_width()*0.05:
            self.translation_move_map(-10, 0)
        if mouse_pos[0] > self.screen.display.get_width()*0.95:
            self.translation_move_map(+10, 0)
        if mouse_pos[1] < self.screen.display.get_height()*0.05:
            self.translation_move_map(0, -10)
        if mouse_pos[1] > self.screen.display.get_height()*0.95:
            self.translation_move_map(0, +10) 

#    def load_all_airport(self, list_airports):
#        for airport in list_airports:
#            aeroport = Airport(airport[0], airport[1], airport[2])
#            self.group.add(aeroport)

    def update(self):
        self.group.update()
        self.group.draw(self.screen.get_display())