from screen import Screen
from map import Map
import pygame

class Game:
    def __init__(self):
        self.running = True
        self.screen = Screen()
        self.map = Map(self.screen)
        self.dragging = False
        self.last_mouse_pos = (0, 0)


    def handle_events(self):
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
                    self.map.translation_move_map(mouse_pos, self.last_mouse_pos)
                    self.last_mouse_pos=mouse_pos 

                

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 3:
                    self.dragging = False


            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 3:
                    self.dragging = True
                    
                    self.last_mouse_pos = pygame.mouse.get_pos()
                
    def run(self):
        while self.running:
            self.handle_events()
            self.map.update()
            self.screen.update()