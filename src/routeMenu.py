import pygame
from button import Button

class RouteMenu:
    def __init__(self, screen, route, isShow=False, wasBuy=None):
        self.screen = screen
        self.route = route
        self.show = isShow


        self.height = 350
        self.width = (self.height*208)/100

        self.screen_size = self.screen.get_size()

        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 18)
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


                                            #x                                  #y
        self.btnBuy_rect = pygame.Rect(self.initBuyButton_rect.topleft[0],self.initBuyButton_rect.topleft[1], self.initBuyButton_width, self.initBuyButton_height)

        self.wasBuy = wasBuy


    def showBuyData(self, price):
        self.screen.get_display().blit(self.initBuyButton_image, self.initBuyButton_rect)
        
        buyTitleText = self.fontBig_bold.render("Acheter", True, (0,0,0))
        buyTitleText_rect = buyTitleText.get_rect(center=(645, 230))
        self.screen.get_display().blit(buyTitleText, buyTitleText_rect)

        priceText = self.fontMedium.render(price, True, (0,0,0))
        priceText_rect = buyTitleText.get_rect(center=(650, 437))
        self.screen.get_display().blit(priceText, priceText_rect)

        self.screen.get_display().blit(self.moneyIcon_image, self.moneyIcon_rect)



       
    def draw(self):
        self.screen.get_display().blit(self.bg_image, self.backgroud_rect)
        if not self.wasBuy:
            self.showBuyData("2000")
            
            #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), self.btnBuy_rect)


    def handle_button(self, mouse_pos):
        if not self.backgroud_rect.collidepoint(mouse_pos): # si pas de collision avec le bg
            self.show = False

        if not self.wasBuy and self.btnBuy_rect.collidepoint(mouse_pos):
            self.wasBuy = True
        

    def update(self):
        if self.show:
            self.draw()