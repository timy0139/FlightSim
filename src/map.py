import pygame
import pytmx
import pyscroll
from screen import Screen
from airport import Airport
from load_airports import load_airports
import utils
from country import Country
from sql import Sql
from countryManager import CountryManager
class Map:
    def __init__(self, screen: Screen, airportManager, countryManager, activePLayer):
        self.activePlayer = activePLayer
        self.screen = screen
        self.tmx_data = None
        self.map_layer = None
        self.group = None 
        self.zoom_level = utils.INIT_ZOOM
        self.countryManager = countryManager
        self.airportManager = airportManager
        self.countries = []

        self.scroll_pos = [0, 0]

        self.load_map("mapEurope")


    def getZoom(self):
        return self.zoom_level
    
    def load_map(self, map: str):
        """
        Charge la carte tiled
        """
        self.tmx_data = pytmx.load_pygame(f"../assets/tiledProject/map/{map}.tmx")
        map_data = pyscroll.data.TiledMapData(self.tmx_data)
        self.map_layer = pyscroll.BufferedRenderer(map_data, self.screen.get_size(), clamp_camera=True) # clamp camera sert a charger que ce qu'on voit
        self.map_layer.zoom = self.zoom_level
        self.group = pyscroll.PyscrollGroup(map_layer=self.map_layer, default_layer=2)

        #self.scroll_pos = [ # au centre de la carte
        #    self.tmx_data.width * self.tmx_data.tilewidth // 2,
        #    self.tmx_data.height * self.tmx_data.tileheight // 2
        #]
        self.scroll_pos = [1000, 2300] # coordonnées initial d'apparition
        self.map_widht = self.tmx_data.width * self.tmx_data.tilewidth // 2
        self.map_height=  self.tmx_data.height * self.tmx_data.tileheight // 2
        self.group.center(self.scroll_pos)

        utils.setMapWidth(self.tmx_data.width * self.tmx_data.tilewidth)
        utils.setMapHeight(self.tmx_data.height * self.tmx_data.tileheight)

        load_airports(self.screen, self.group, self.airportManager, map=self, activePlayer= self.activePlayer)
        self.load_all_countries()

    def getZoom(self):
        return self.map_layer.zoom

    def camera(self, x, y, zoom):
        self.scroll_pos = [x, y]
        self.zoom_level = zoom
        self.map_layer.zoom = zoom
        self.group.center((x, y))

    def getCameraPos(self):
        return (self.scroll_pos[0], self.scroll_pos[1])


    def zoom_in(self):
        """
        Zoom avant sur la map tiled
        """
        self.zoom_level = min(utils.MAX_ZOOM, self.zoom_level + 0.1)
        self.map_layer.zoom = self.zoom_level
        self.group.center(self.scroll_pos)  # Recentrer après zoom

    def zoom_out(self):
        """
        Zoom arriere sur la map tiled
        """

        self.zoom_level = max(utils.MIN_ZOOM, self.zoom_level - 0.1)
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
        screen_width, screen_height = self.screen.get_size()
        if mouse_pos[0] < screen_width*0.01:
            self.translation_move_map(-10, 0)
        if mouse_pos[0] > screen_width*0.99:
            self.translation_move_map(+10, 0)
        if mouse_pos[1] < screen_height*0.01:
            self.translation_move_map(0, -10)
        if mouse_pos[1] > screen_height*0.99:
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
        # réecriture de la fonction pour etre en o(n) au lieu de n²
        # on recupere deja tous les objects pour ne pas partir sur du o(2n²)
        pin_image = {obj.name: obj for obj in self.tmx_data.get_layer_by_name("pinImage") if obj.name.startswith("pin_pays_")}
        delimitation_pays = {obj.name: obj for obj in self.tmx_data.get_layer_by_name("delimitationPays") if obj.name.startswith("pays_")}
        text_pays = {obj.name: obj for obj in self.tmx_data.get_layer_by_name("textPays") if obj.name.startswith("text_")}
        Linkcountry_id ={}
        sql_countries = Sql.recup_all_countries(self.activePlayer)
        for country in sql_countries:
            Linkcountry_id[country[2]] = country[0]

        for pin_name, pin_obj in pin_image.items():
            # nom, obj en lui meme
            country_name = pin_name.replace("pin_pays_", "")
            delimitation_obj = delimitation_pays.get(f"pays_{country_name}")
            textObj = text_pays.get(f"text_{country_name}") 
            # on fait des get pour eviter les erreurs si ca existe pas

            if delimitation_obj and hasattr(delimitation_obj, 'points') and textObj:
                showFullText = getattr(textObj, "showFullText", True)
                personalizedText=getattr(textObj, "personalizedText", country_name)
                personalizedTextSize=getattr(textObj, "personalizedTextSize", 36)
                id_country =Linkcountry_id[country_name]
                pays = Country(self, name=country_name, co=(pin_obj.x, pin_obj.y), coText=(textObj.x, textObj.y, textObj.textRotation) ,polygon=[(p.x, p.y) for p in delimitation_obj.points], showFullText=showFullText, personalizedText=personalizedText, personalizedTextSize=personalizedTextSize, airportManager=self.airportManager, id = id_country)
                self.countryManager.addCountry(pays)
                self.countries.append(pays)
                self.group.add(pays, layer=1)

                for airport in self.airportManager.getAirports():
                    if airport.getCountryName() == country_name: # on recup les airports du meme pays
                        # on les enregistre dans country
                        pays.addAiport(airport)
                        # on les affiches pas
                        airport.setShow(False)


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
    

    def screen_capture(self, filename):
        map_width = utils.MAP_WIDTH
        map_height = utils.MAP_HEIGHT
      
        surface = pygame.Surface((map_width, map_height))

        map_data = pyscroll.data.TiledMapData(self.tmx_data)
        rendu = pyscroll.BufferedRenderer(map_data, (map_width, map_height), clamp_camera=False)
        rendu.zoom=1

        group = pyscroll.PyscrollGroup(map_layer=rendu, default_layer=2)

        for country in self.countries:
            if not country.getIsBuy():  
                group.add(country, layer=1)

        for airport in self.airportManager.getAirports():
            if airport.show:  
                group.add(airport, layer=2)

        for route in self.airportManager.getRoutes():
            if not route.is_temp: 
                group.add(route, layer=2)

        for route in self.airportManager.getRoutes():
            for plane in route.getPlanes():
                group.add(plane, layer=4)

      
        group.update()
        group.draw(surface)

        pygame.image.save(surface, filename)

    def update(self):
        self.group.update()
        self.group.draw(self.screen.get_display())