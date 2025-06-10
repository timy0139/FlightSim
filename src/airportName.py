import pygame

class AirportName(pygame.sprite.Sprite):
    def __init__(self, screen, map, airport, isShow=False):
        super().__init__()
        self.airport= airport
        self.screen = screen
        self.show = isShow
        self.map = map # pour recuperer le niveau de zoom

        self.FONT = pygame.font.Font("../assets/fonts/PixelFont.ttf", 20)


        self.name_text = self.FONT.render(self.airport.getName(), True, (0, 0, 0))
        self.text_size = self.name_text.get_size()

        self.image = pygame.Surface(self.text_size, (pygame.SRCALPHA))
        #self.image.blit(self.name_text, (0, 0))
        self.rect = self.name_text.get_rect(topleft=(self.airport.x-self.text_size[0]//2, self.airport.y-40))

        self.delayLimit = 2 # temps pendant lequel on veut afficher le nom du pays
        self.showDelay = 0.0 # si le pays est hover et si le zoom est trop faible, on veut afficher le nom du pays pendant quelques secondes

    def draw(self):

        if self.show and self.airport.show:
            self.rect = self.name_text.get_rect(topleft=(self.airport.x-self.text_size[0]//2, self.airport.y-40))
            self.image.blit(self.name_text, (0, 0))
        else:
            self.rect = pygame.Rect(0, 0, 0, 0)


    def updateDelay(self):
        # quand le texte est hover, on l'affiche self.delayLimit secondes
        if self.showDelay>= self.delayLimit:
            self.show = False
            self.airport.setHover(False)
            self.showDelay = 0.0
        
        elif self.showDelay > 0.0 or self.airport.getHover(): # si on a deja commencé a compté ou si jamais l'aeroport vient d'etre hover
            self.showDelay+= self.screen.get_delta_time()/1000
            self.show = True

    def setShow(self, val):
        self.show = val

    def update(self):
        if self.map.getZoom() >=1.5: # si  le zoom est elevé, on affiche les noms
            self.show = True
        else:
            self.show = False
            
        self.updateDelay() # on update le delay depuis combien le texte est affiché si c'est le cas

        self.draw()