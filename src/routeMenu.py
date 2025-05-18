import pygame
from button import Button
from plane import Plane

class RouteMenu:
    def __init__(self, screen, map, route, isShow=False, wasBuy=None):
        self.screen = screen
        self.route = route
        self.show = isShow
        self.map = map


        self.height = 350
        self.width = (self.height*208)/100

        self.screen_size = self.screen.get_size()

        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 18)
        self.fontSm = pygame.font.Font("../assets/fonts/PixelFont.ttf", 14)
        self.fontBig = pygame.font.Font("../assets/fonts/PixelFont.ttf", 24)
        self.fontBig_bold = pygame.font.Font("../assets/fonts/PixelFont.ttf", 24)
        self.fontBig_bold.set_bold(True)
        self.fontMedium = pygame.font.Font("../assets/fonts/PixelFont.ttf", 22)

        self.font_bold = pygame.font.Font("../assets/fonts/PixelFont.ttf", 18)
        self.font_bold.set_bold(True)
        
        self.bg_image = pygame.image.load("../assets/images/hud/designBoxRoute.png").convert_alpha()
        self.backgroud_rect = pygame.Rect((self.screen_size[0] - self.width) // 2, ((self.screen_size[1] - self.height) // 2)-50, self.width, self.height)
        self.bg_image = pygame.transform.scale(self.bg_image, (self.width, self.height))


        self.initBuyButton_image = pygame.image.load("../assets/images/enableButton.png").convert_alpha()
        self.initBuyButton_height = 55
        self.initBuyButton_width = self.initBuyButton_height*76/16
        self.initBuyButton_image = pygame.transform.scale(self.initBuyButton_image, (self.initBuyButton_width, self.initBuyButton_height))

        self.initBuyButton_rect = pygame.Rect(((self.screen_size[0] - self.initBuyButton_width) // 2), 408, self.initBuyButton_width, self.initBuyButton_height)

        self.moneyIcon_image = pygame.image.load("../assets/images/money2.png").convert_alpha()
        self.moneyIconSize = 32
        self.moneyIcon_image = pygame.transform.scale(self.moneyIcon_image, (self.moneyIconSize, self.moneyIconSize))
        self.moneyIcon_rect = pygame.Rect(685, 420, self.moneyIconSize, self.moneyIconSize)

        self.moneyIcon_image_sm = pygame.image.load("../assets/images/money2.png").convert_alpha()
        self.moneyIconSize_sm = 22
        self.moneyIcon_image_sm = pygame.transform.scale(self.moneyIcon_image_sm, (self.moneyIconSize_sm, self.moneyIconSize_sm))

        self.lockIcon_image = pygame.image.load("../assets/images/locked.png").convert_alpha()
        self.lockIcon_size = 56
        self.lockIcon_image = pygame.transform.scale(self.lockIcon_image,(self.lockIcon_size, self.lockIcon_size))

                                            #x                                  #y
        self.btnBuy_rect = pygame.Rect(self.initBuyButton_rect.topleft[0],self.initBuyButton_rect.topleft[1], self.initBuyButton_width, self.initBuyButton_height)

        self.btnBuyPlaneLock_rect = pygame.Rect(0, 0, 0, 0)

        self.plane_imageList = []
        self.plane_size = 75
        for i in range(1,6):
            img = pygame.image.load(f"../assets/images/planes/level{i}.png").convert_alpha()
            self.plane_imageList.append(pygame.transform.scale(img, (self.plane_size, self.plane_size)))


        

        self.wasBuy = wasBuy

        self.wantBuyNewPlane = False

    def showTitle(self):
        buyTitleText = self.fontBig_bold.render(f"{self.route.start_airport.name} - {self.route.end_airport.name}", True, (0,0,0))
        buyTitleText_rect = buyTitleText.get_rect(center=(645, 230))
        self.screen.get_display().blit(buyTitleText, buyTitleText_rect)


    def showBuyData(self, price, titre):
        self.screen.get_display().blit(self.initBuyButton_image, self.initBuyButton_rect)
        
        buyTitleText = self.fontBig_bold.render(titre, True, (0,0,0))
        buyTitleText_rect = buyTitleText.get_rect(center=(645, 230))
        self.screen.get_display().blit(buyTitleText, buyTitleText_rect)

        priceText = self.fontMedium.render(price, True, (0,0,0))
        priceText_rect = buyTitleText.get_rect(center=(675, 437))
        self.screen.get_display().blit(priceText, priceText_rect)

        self.screen.get_display().blit(self.moneyIcon_image, self.moneyIcon_rect)

    def showLockedPlane(self, numberOfLockedPlane):
        for i in range(numberOfLockedPlane):
            lockIcon_rect = pygame.Rect(836-i*112, 317, self.lockIcon_size, self.lockIcon_size)
            self.screen.get_display().blit(self.lockIcon_image, lockIcon_rect)

  

    def showLockedPlanePrice(self, numberOfLockedPlane):
        #PRIX A DEFINIR
        price = 500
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
            plane_rect=pygame.Rect(378, 309, self.plane_size, self.plane_size)
            self.screen.get_display().blit(self.plane_imageList[0], plane_rect)

        else:
            planes = self.route.getPlanes()
            for i in range(len(planes)):
                plane_rect = pygame.Rect(378 + i*112, 309, self.plane_size, self.plane_size)
                planeLevel = planes[i].getLevel() # de 1 a 6
                self.screen.get_display().blit(self.plane_imageList[planeLevel-1], plane_rect)
                


       
    def draw(self):
        self.screen.get_display().blit(self.bg_image, self.backgroud_rect)

        self.showBuyPlane()
        
        if not self.wasBuy:
            self.showBuyData("2000", "Acheter la ligne")
            self.showLockedPlane(4)
        else:
            if 5-self.route.getNumberOfPlanes() > 0:
                self.showLockedPlane(5-self.route.getNumberOfPlanes())
                self.showLockedPlanePrice(5-self.route.getNumberOfPlanes())


        if self.wasBuy and self.wantBuyNewPlane:
            if 5-self.route.getNumberOfPlanes()>0:
                self.showBuyData("2000", "Acheter un avion")
                self.showLockedPlane(5-self.route.getNumberOfPlanes())  
        if self.wasBuy and not self.wantBuyNewPlane:
            self.showTitle()
            #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), self.btnBuy_rect)


    def handle_button(self, mouse_pos):
        if not self.backgroud_rect.collidepoint(mouse_pos): # si pas de collision avec le bg
            self.show = False

        if not self.wasBuy and self.btnBuy_rect.collidepoint(mouse_pos) and not self.btnBuyPlaneLock_rect:
            self.wasBuy = True

        if self.wasBuy and self.btnBuyPlaneLock_rect.collidepoint(mouse_pos):
            self.wantBuyNewPlane = True

        else:
            self.wantBuyNewPlane = False
        
        if self.wasBuy and self.btnBuy_rect.collidepoint(mouse_pos) and self.btnBuyPlaneLock_rect: # si on veut acheter un avion :
            self.wantBuyNewPlane = False # deja on remet a false pour pas en acheté a l'infini
            # puis on ajoute un nouvel avion
            #
            # A FAIRE
            # ON PEUX FAIRE EN SORTE DE FAIRE LE GROUP ET LA CREATION DE L'AVION ETC TOUT CA DANS ROUTE.ADDPLANE 
            #
            plane = Plane(self.route, speed=900, screen=self.screen)
            self.map.group.add(plane)




    def update(self):
        if self.show:
            self.draw()