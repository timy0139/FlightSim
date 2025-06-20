import pygame
from button import Button
from plane import Plane
from flightroute import FlightRoute
from player import Player
import json
class RouteMenu:
    def __init__(self, screen, map, route, player, isShow=False, wasBuy=None):
        self.screen = screen
        self.route :FlightRoute= route
        self.show = isShow
        self.map = map
        self.player:Player = player



        #lecture du fichier json
        with open("game_data.json") as f:
            data = json.load(f)
        routeMenu_data = data["routeMenu"]

        self.height = int(routeMenu_data["display"]["height"])
        self.width = int(self.height*routeMenu_data["display"]["width_ratio"])

        self.screen_size = self.screen.get_size()
        #les clefs sont des strings donc on les convertit
        self.plane_price = {int(clef): value for clef, value in routeMenu_data["plane_price"].items()}

        self.font = pygame.font.Font(routeMenu_data["font_path"], routeMenu_data["font_sizes"]["normal"])
        self.fontSm = pygame.font.Font(routeMenu_data["font_path"], routeMenu_data["font_sizes"]["Small"])
        self.fontMedium = pygame.font.Font(routeMenu_data["font_path"], routeMenu_data["font_sizes"]["Medium"])
        self.fontBig = pygame.font.Font(routeMenu_data["font_path"], routeMenu_data["font_sizes"]["Big"])
        self.font_bold = pygame.font.Font(routeMenu_data["font_path"], routeMenu_data["font_sizes"]["normal"])
        self.fontBig_bold = pygame.font.Font(routeMenu_data["font_path"], routeMenu_data["font_sizes"]["Big"])
        self.fontBig_bold.set_bold(True)
        self.font_bold.set_bold(True)
        
        self.bg_image = pygame.image.load(routeMenu_data["display"]["path"]["bg_image"]).convert_alpha()
        self.backgroud_rect = pygame.Rect((self.screen_size[0] - self.width) // 2, ((self.screen_size[1] - self.height) // 2)-50, self.width, self.height)
        self.bg_image = pygame.transform.scale(self.bg_image, (self.width, self.height))


        self.initBuyButton_image = pygame.image.load(routeMenu_data["display"]["path"]["initBuyButton_image"]).convert_alpha()
        self.disabledInitBuyButton_image = pygame.image.load(routeMenu_data["display"]["path"]["disabledInitBuyButton_image"]).convert_alpha()
        self.initBuyButton_height = int(routeMenu_data["display"]["position"]["initBuyButton_height"])
        self.initBuyButton_width = int(self.initBuyButton_height*routeMenu_data["display"]["position"]["initBuyButton_width"])


        self.initBuyButton_image = pygame.transform.scale(self.initBuyButton_image, (self.initBuyButton_width, self.initBuyButton_height))
        self.disabledInitBuyButton_image = pygame.transform.scale(self.disabledInitBuyButton_image, (self.initBuyButton_width, self.initBuyButton_height))

        self.initBuyButton_rect = pygame.Rect(((self.screen_size[0] - self.initBuyButton_width) // 2), 408, self.initBuyButton_width, self.initBuyButton_height)

        self.moneyIcon_image = pygame.image.load(routeMenu_data["display"]["path"]["moneyIcon_image"]).convert_alpha()
        self.moneyIconSize = int(routeMenu_data["display"]["position"]["moneyIconSize"])
        self.moneyIcon_image = pygame.transform.scale(self.moneyIcon_image, (self.moneyIconSize, self.moneyIconSize))
        self.moneyIcon_rect = pygame.Rect(685, 420, self.moneyIconSize, self.moneyIconSize)

        self.moneyIcon_image_sm = pygame.image.load(routeMenu_data["display"]["path"]["moneyIcon_image"]).convert_alpha()
        self.moneyIconSize_sm = int(routeMenu_data["display"]["position"]["moneyIconSize_sm"])
        self.moneyIcon_image_sm = pygame.transform.scale(self.moneyIcon_image_sm, (self.moneyIconSize_sm, self.moneyIconSize_sm))

        self.lockIcon_image = pygame.image.load(routeMenu_data["display"]["path"]["lockIcon_image"]).convert_alpha()
        self.lockIcon_size = int(routeMenu_data["display"]["position"]["lockIcon_size"])
        self.lockIcon_image = pygame.transform.scale(self.lockIcon_image,(self.lockIcon_size, self.lockIcon_size))

                                            #x                                  #y
        self.btnBuy_rect = pygame.Rect(self.initBuyButton_rect.topleft[0],self.initBuyButton_rect.topleft[1], self.initBuyButton_width, self.initBuyButton_height)

        self.btnBuyPlaneLock_rect = pygame.Rect(0, 0, 0, 0)

        self.plane_imageList = []

        self.plane_size = int(routeMenu_data["display"]["plane_size"])


        
        self.price = self.route.getPrice()
        for i in range(1,8):
            niveau = "Bonus" if i == 7 else i
            img = pygame.image.load(f"../assets/images/planes/level{niveau}.png").convert_alpha()

            self.plane_imageList.append(pygame.transform.scale(img, (self.plane_size, self.plane_size)))


        self.plane1_rect = pygame.Rect(0,0,0,0)
        self.plane2_rect = pygame.Rect(0,0,0,0)
        self.plane3_rect = pygame.Rect(0,0,0,0)
        self.plane4_rect = pygame.Rect(0,0,0,0)
        self.plane5_rect = pygame.Rect(0,0,0,0)

        self.showPlaneHUD:Plane|None = None

        self.wasBuy = wasBuy

        self.wantBuyNewPlane = False

    def setShow(self, status=True):
        self.show = status

    def showTitle(self):
        buyTitleText = self.fontBig_bold.render(f"{self.route.start_airport.name} - {self.route.end_airport.name}", True, (0,0,0))
        buyTitleText_rect = buyTitleText.get_rect(center=(645, 230))
        self.screen.get_display().blit(buyTitleText, buyTitleText_rect)


    def showBuyData(self, price, titre):
        if self.player.get_argent() >= price:
            priceText = self.fontMedium.render(str(price), True, (0,0,0))
            self.screen.get_display().blit(self.initBuyButton_image, self.initBuyButton_rect)
        else:
            priceText = self.fontMedium.render(str(price), True, (150,150,150))
            self.screen.get_display().blit(self.disabledInitBuyButton_image, self.initBuyButton_rect)

        
        buyTitleText = self.fontBig_bold.render(titre, True, (0,0,0))
        buyTitleText_rect = buyTitleText.get_rect(center=(645, 230))
        self.screen.get_display().blit(buyTitleText, buyTitleText_rect)

        priceText_rect = buyTitleText.get_rect(center=(675, 437))
        self.screen.get_display().blit(priceText, priceText_rect)

        self.screen.get_display().blit(self.moneyIcon_image, self.moneyIcon_rect)

    def showLockedPlane(self, numberOfLockedPlane):
        for i in range(numberOfLockedPlane):
            lockIcon_rect = pygame.Rect(836-i*112, 317, self.lockIcon_size, self.lockIcon_size)
            self.screen.get_display().blit(self.lockIcon_image, lockIcon_rect)

  

    def showLockedPlanePrice(self, numberOfLockedPlane):
        #PRIX A DEFINIR
        price = self.plane_price[self.route.getNumberOfPlanes()+1]
        textPos = 495+(4-numberOfLockedPlane)*112
        priceText = self.fontSm.render(str(price), True, (0,0,0))
        priceText_rect = priceText.get_rect(topleft=(textPos, 388))
        self.screen.get_display().blit(priceText, priceText_rect)

        moneyIcon_rect_sm = pygame.Rect(textPos+len(str(price))*11 + 3, 388, self.moneyIconSize, self.moneyIconSize)
        self.screen.get_display().blit(self.moneyIcon_image_sm, moneyIcon_rect_sm)


        self.btnBuyPlaneLock_rect = pygame.Rect(491+(4-numberOfLockedPlane)*112, 306, 74, 74)


    def showBuyPlane(self):
        #491+(4-numberOfLockedPlane)*112, 306, 74, 74
        if not self.wasBuy:
            plane_image_rect=pygame.Rect(378, 309, self.plane_size, self.plane_size)
            self.screen.get_display().blit(self.plane_imageList[0], plane_image_rect)

        else:
            planes = self.route.getPlanes()
            for i in range(len(planes)):
                plane_image_rect = pygame.Rect(378 + i*112, 309, self.plane_size, self.plane_size)
                planeLevel = planes[i].getLevel() # de 1 a 6
                self.screen.get_display().blit(self.plane_imageList[planeLevel-1], plane_image_rect)
                plane_rect = pygame.Rect(375 + i*112, 302, 80, 82)
                match i:
                    case 0:
                        self.plane1_rect = plane_rect
                    case 1:
                        self.plane2_rect = plane_rect
                    case 2:
                        self.plane3_rect = plane_rect
                    case 3:
                        self.plane4_rect = plane_rect
                    case 4:
                        self.plane5_rect = plane_rect
                #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), plane_rect)

                


                


       
    def draw(self):
        self.screen.get_display().blit(self.bg_image, self.backgroud_rect)

        self.showBuyPlane()
        
        if not self.wasBuy:
            self.showBuyData(self.price, "Acheter la ligne")
            self.showLockedPlane(4)
        else:
            if 5-self.route.getNumberOfPlanes() > 0:
                self.showLockedPlane(5-self.route.getNumberOfPlanes())
                self.showLockedPlanePrice(5-self.route.getNumberOfPlanes())


        if self.wasBuy and self.wantBuyNewPlane:
            if 5-self.route.getNumberOfPlanes()>0:
                price = self.plane_price[self.route.getNumberOfPlanes()+1]
                self.showBuyData(price, "Acheter un avion")
                self.showLockedPlane(5-self.route.getNumberOfPlanes())  
        if self.wasBuy and not self.wantBuyNewPlane:
            self.showTitle()
            #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), self.btnBuy_rect)            


    def handle_button(self, mouse_pos):
        

        if not self.wasBuy and self.btnBuy_rect.collidepoint(mouse_pos) and not self.btnBuyPlaneLock_rect and (mouse_pos[0] > self.btnBuy_rect.left + 41) and (mouse_pos[0] < self.btnBuy_rect.right - 41):
            valid = self.player.depense(self.price)
            if valid:       
                self.wasBuy = True

        elif self.wasBuy and self.btnBuy_rect.collidepoint(mouse_pos) and self.btnBuyPlaneLock_rect and (mouse_pos[0] > self.btnBuy_rect.left + 41) and (mouse_pos[0] < self.btnBuy_rect.right - 41): # si on veut acheter un avion :
             # deja on remet a false pour pas en acheté a l'infini
            # puis on ajoute un nouvel avion
            #
            # A FAIRE
            # ON PEUX FAIRE EN SORTE DE FAIRE LE GROUP ET LA CREATION DE L'AVION ETC TOUT CA DANS ROUTE.ADDPLANE 
            #
            if self.wantBuyNewPlane:
                price = self.plane_price[self.route.getNumberOfPlanes()+1]
                valid = self.player.depense(price)
                if valid:
                    id = str(self.route.start_airport.getName())+str(self.route.end_airport.getName())+str(len(self.route.getPlanes())+1)
                    plane = Plane(id, self.route, screen=self.screen, player=self.player)
                    self.map.group.add(plane, layer=4)
                    self.btnBuyPlaneLock_rect = pygame.Rect(0, 0, 0, 0)
                    self.wantBuyNewPlane = False
        
        elif not self.backgroud_rect.collidepoint(mouse_pos) or (mouse_pos[0] < self.backgroud_rect.left + 60) or (mouse_pos[0] > self.backgroud_rect.right - 60) or (mouse_pos[1] < self.backgroud_rect.top + 50) or (mouse_pos[1] > self.backgroud_rect.bottom - 50): # si pas de collision avec le bg
            self.show = False

        if self.wasBuy and self.btnBuyPlaneLock_rect.collidepoint(mouse_pos):
            self.wantBuyNewPlane = True
        else:
            self.wantBuyNewPlane = False



        if self.plane1_rect.collidepoint(mouse_pos):
            self.show = False
            self.showPlaneHUD = self.route.getPlanes()[0]
            #print(self.showPlaneHUD)
        elif self.plane2_rect.collidepoint(mouse_pos):

            self.show = False
            self.showPlaneHUD = self.route.getPlanes()[1]
        elif self.plane3_rect.collidepoint(mouse_pos):
            self.show = False
            self.showPlaneHUD = self.route.getPlanes()[2]
        elif self.plane4_rect.collidepoint(mouse_pos):
            self.show = False
            self.showPlaneHUD = self.route.getPlanes()[3]
        elif self.plane5_rect.collidepoint(mouse_pos):
            self.show = False
            self.showPlaneHUD = self.route.getPlanes()[4]

            # le hud route ne sera pas supprimé mais simplement caché afin de permettre un retour en arrière




    def update(self):
        if self.show:
            self.draw()