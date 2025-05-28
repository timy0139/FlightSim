import pygame
import pytmx
import pyscroll
from screen import Screen
from airport import Airport
from load_airports import load_airports
import utils
from country import Country
class Map:
    def __init__(self, screen: Screen, airportManager):
        self.screen = screen
        self.tmx_data = None
        self.map_layer = None
        self.group = None 
        self.zoom_level = 1

        self.airportManager = airportManager
        self.countries = []

        self.scroll_pos = [0, 0]

        self.load_map("mapEurope")



    
    def load_map(self, map: str):
        """
        Charge la carte tiled
        """
        self.tmx_data = pytmx.load_pygame(f"../assets/tiledProject/map/{map}.tmx")
        map_data = pyscroll.data.TiledMapData(self.tmx_data)
        self.map_layer = pyscroll.BufferedRenderer(map_data, self.screen.get_size(), clamp_camera=True) # clamp camera sert a charger que ce qu'on voit
        self.map_layer.zoom = self.zoom_level
        self.group = pyscroll.PyscrollGroup(map_layer=self.map_layer, default_layer=2)

        self.scroll_pos = [
            self.tmx_data.width * self.tmx_data.tilewidth // 2,
            self.tmx_data.height * self.tmx_data.tileheight // 2
        ]
        self.map_widht = self.tmx_data.width * self.tmx_data.tilewidth // 2
        self.map_height=   self.tmx_data.height * self.tmx_data.tileheight // 2
        self.group.center(self.scroll_pos)


        utils.setMapWidth(self.tmx_data.width * self.tmx_data.tilewidth)
        utils.setMapHeight(self.tmx_data.height * self.tmx_data.tileheight)

        load_airports(self.screen, self.group, self.airportManager)
        self.load_all_countries()


    def zoom_in(self):
        """
        Zoom avant sur la map tiled
        """
        self.zoom_level = min(5, self.zoom_level + 0.1)
        self.map_layer.zoom = self.zoom_level
        self.group.center(self.scroll_pos)  # Recentrer après zoom

    def zoom_out(self):
        """
        Zoom arriere sur la map tiled
        """

        self.zoom_level = max(1, self.zoom_level - 0.1)
        self.map_layer.zoom = self.zoom_level
        self.group.center(self.scroll_pos)  # Recentrer après zoom



    def translation_move_map(self, dx:int, dy:int):
        """
        Effectue la translation demandé sur la map tiled
        Varie en fonction de dx et de dy
        """
        view = self.group.view

        view.x += dx / self.zoom_level
        view.y += dy / self.zoom_level
        
        self.scroll_pos = [view.centerx, view.centery]

        self.group.center((view.centerx, view.centery))

    def translate_map_with_mouse_pos(self, mouse_pos:tuple[int]):
        """
        Detecte la necessité d'une translation de la map tiled en fonction de la souris et de comment elle se deplace
        """
        if mouse_pos[0] < self.screen.display.get_width()*0.05:
            self.translation_move_map(-10, 0)
        if mouse_pos[0] > self.screen.display.get_width()*0.95:
            self.translation_move_map(+10, 0)
        if mouse_pos[1] < self.screen.display.get_height()*0.05:
            self.translation_move_map(0, -10)
        if mouse_pos[1] > self.screen.display.get_height()*0.95:
            self.translation_move_map(0, +10) 

    def shift_arrow_key(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.translation_move_map(-10, 0)
        if keys[pygame.K_RIGHT]:
            self.translation_move_map(+10, 0)
        if keys[pygame.K_UP]:
            self.translation_move_map(0, -10)
        if keys[pygame.K_DOWN]:
            self.translation_move_map(0, +10)


    def load_all_countries(self):
        
        for obj in self.tmx_data.get_layer_by_name("pinImage"):
            if "pin_pays_" in obj.name:
                country_name = obj.name.replace("pin_pays_", "")
                polygonObj = None
                textObj=None

                for tmx_obj in self.tmx_data.get_layer_by_name("delimitationPays"): # on cherche la hitbox correspondante dans les objs
                    if tmx_obj.name == f"pays_{country_name}" and hasattr(tmx_obj, 'points'):
                        polygonObj = tmx_obj
                        break
                
                for text_tmx_obj in self.tmx_data.get_layer_by_name("textPays"):
                    if text_tmx_obj.name == f"text_{country_name}":
                        textObj=text_tmx_obj


                if hasattr(polygonObj, 'points'):

                    showFullText = True
                    personalizedText=country_name
                    personalizedTextSize=36
                    if hasattr(textObj, "showFullText"):
                        showFullText = textObj.showFullText
                    if hasattr(textObj, "personalizedText"):
                        personalizedText = textObj.personalizedText
                    if hasattr(textObj, "personalizedTextSize"):
                        personalizedTextSize = textObj.personalizedTextSize
                        
                    pays = Country(self, name=country_name, co=(obj.x, obj.y), coText=(textObj.x, textObj.y, textObj.textRotation) ,polygon=[(p.x, p.y) for p in polygonObj.points], showFullText=showFullText, personalizedText=personalizedText, personalizedTextSize=personalizedTextSize, airportManager=self.airportManager)
                    self.countries.append(pays)
                    self.group.add(pays)
                    
                    for airport in self.airportManager.getAirports():
                        if airport.getCountryName() == country_name: # on recup les airports du meme pays
                            # on les enregistre dans country
                            pays.addAiport(airport)
                            # on les affiches pas
                            airport.setShow(False)
                #pays.loadImage()



    #def load_all_airport(self):
    #    """
    #    Charge tous les aeroports qui sont detecté grace a leur tag name attribué sur tiled
    #    """
    #    for obj in self.tmx_data.objects:
    #        if obj.name.startswith("id_ville"):
    #            aeroport = Airport(obj.x, obj.y, self.screen, name=obj.CityName, airport_manager=self.airportManager)
    #            self.group.add(aeroport)
    #            self.airportManager.addAirport(aeroport)



    def screen_co_to_map_co(self, mouse_pos):
        """
        Traduction des coordonées de la souris a leur equivalent sur la map tiled
        """
        camera_pos = self.group.view.topleft

        world_co_x = camera_pos[0] + (mouse_pos[0]/self.zoom_level)
        world_co_y = camera_pos[1] + (mouse_pos[1]/self.zoom_level)

        return (world_co_x, world_co_y)
    

    def getScreen(self):
        return self.screen


    def update(self):
        self.group.update()
        self.group.draw(self.screen.get_display())