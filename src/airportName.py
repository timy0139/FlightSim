import pygame
from airport import Airport


class AIportName():
    def __init__(self):
        self.airport:Airport

    """"
    def afficheName(self):

        self.airportNameText = self.font.render(self.name, True, (0, 0, 0))
        self.airportNameText_rect = self.airportNameText.get_rect(center=(self.x, self.y+20))

        
        self.screen.get_display().blit(self.airportNameText, self.airportNameText_rect)

    def drawAfficheName(self):
        self.afficheName()
        self.timeNameAirport = 0.0
        
    def updateAirportName(self):
        if self.timeNameAirport < 1:

            self.screen.get_display().blit(self.airportNameText, self.airportNameText_rect)
    """