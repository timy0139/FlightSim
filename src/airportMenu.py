import pygame
from button import Button
from airport import Airport
class AirportMenu:
    def __init__(self, screen, airport):
        self.screen = screen
        self.airport:Airport|None = airport
        self.show = False

        self.width = 550
        self.height = 680

        self.background_color = (255, 255, 255)  
        self.close_button_color = (255, 0, 0)
        self.text_color = (0, 0, 0) 

        self.onglet = 1


        self.screen_size = self.screen.get_size()

        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 18)
        self.font_bold = pygame.font.Font("../assets/fonts/PixelFont.ttf", 18)
        self.font_bold.set_bold(True)

        self.fontMedium = pygame.font.Font("../assets/fonts/PixelFont.ttf", 22)
        self.fontBig = pygame.font.Font("../assets/fonts/PixelFont.ttf", 24)
        self.fontBig_bold = pygame.font.Font("../assets/fonts/PixelFont.ttf", 24)
        self.fontBig_bold.set_bold(True)

        self.fontLittle = pygame.font.Font("../assets/fonts/PixelFont.ttf", 16)

        self.star_image = pygame.image.load("../assets/images/star.png").convert_alpha()
        self.star_image_size = 36
        self.star_image = pygame.transform.scale(self.star_image, (self.star_image_size, self.star_image_size))


        self.bg1_image = pygame.image.load("../assets/images/hud/designBoxAirport.png").convert_alpha()
        self.bg2_image = pygame.image.load("../assets/images/hud/designBoxAirport2.png").convert_alpha()

        self.backgroud_rect = pygame.Rect((self.screen_size[0] - self.width) // 2, (self.screen_size[1] - self.height) // 2, self.width, self.height)
        self.bg1_image = pygame.transform.scale(self.bg1_image, (self.width, self.height))
        self.bg2_image = pygame.transform.scale(self.bg2_image, (self.width, self.height))


        self.btnPage1_rect = pygame.Rect(445, 90, 100, 75)
        self.btnPage2_rect = pygame.Rect(575, 90, 100, 75)

        self.progress_imageList = []

        # taille de l'image initial : 80*16
        self.progress_height = 75
        self.progress_width = (self.progress_height*80)//16
        for i in range(1,13):
            img = pygame.image.load(f"../assets/images/progressbar_v_{i}.png").convert_alpha()
            self.progress_imageList.append(pygame.transform.scale(img, (self.progress_width, self.progress_height)))


        self.emoji_imageList = []
        emoji_name = ["smile_left", "medium_left", "angry_left"]
        self.emoji_size = 64
        for i in emoji_name:
            img = pygame.image.load(f"../assets/images/{i}.png").convert_alpha()
            self.emoji_imageList.append(pygame.transform.scale(img, (self.emoji_size, self.emoji_size)))

        


        #Les textes


        #self.close_button_size = 32
        #self.close_button_rect = pygame.Rect((self.backgroud_rect.right-self.close_button_size), (self.backgroud_rect.top-self.close_button_size+32), self.close_button_size, self.close_button_size)

        #try:
        #    self.close_button_image = pygame.image.load("../assets/images/close_button.png").convert_alpha()
        #    self.close_button_image = pygame.transform.scale(self.close_button_image, (self.close_button_size, self.close_button_size))
        #except:
        #    self.close_button_image = pygame.Surface((self.close_button_size, self.close_button_size), pygame.SRCALPHA)
        #    self.close_button_image.fill(self.close_button_color)
        self.moneyIcon_image = pygame.image.load("../assets/images/money2.png").convert_alpha()
        self.moneyIconSize = 32
        self.moneyIcon_image = pygame.transform.scale(self.moneyIcon_image, (self.moneyIconSize, self.moneyIconSize))
        self.moneyIcon_rect = pygame.Rect(0, 0, self.moneyIconSize, self.moneyIconSize) 

        self.upgradeButton_image = pygame.image.load("../assets/images/enableButton.png").convert_alpha()
        self.upgradeButton_height = 55
        self.upgradeButton_width = self.upgradeButton_height*76/16
        self.upgradeButton_image = pygame.transform.scale(self.upgradeButton_image, (self.upgradeButton_width, self.upgradeButton_height))

        self.upgradeButton_rect = pygame.Rect(0, 0, 0, 0)



        self.bg_image = self.bg1_image

    def draw(self):

        self.screen.get_display().blit(self.bg_image, self.backgroud_rect)
        #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), self.btnPage1_rect)
        #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), self.btnPage2_rect)

        self.showEmojiProportionRemplissage()

        if self.onglet == 1:
            self.showTitle(self.airport.name.replace("International", "").replace("Airport", ""))
            self.showAttractivity(self.airport.attractivity)
            self.showLevel(self.airport.level)
            self.showDestination(self.airport.getXMostDestination(3))
            self.showProportionRemplissage()

            if self.airport.getLevel() < self.airport.getLevelMax():
                self.showBuyData()

    def showAttractivity(self, attractivity):
        for i in range(attractivity):
            self.screen.get_display().blit(self.star_image, pygame.Rect(460+i*36,185,self.star_image_size, self.star_image_size))

    def showTitle(self, title):
        airportText = self.font_bold.render(title, True, (0,0,0))
        airportText_rect = airportText.get_rect(topleft=(530, 248))
        self.screen.get_display().blit(airportText, airportText_rect)

    

    def showLevel(self, level):
        level = str(level)
        levelText = self.fontBig_bold.render(level, True, (0,0,0))
        levelText_rect = levelText.get_rect(center=(803, 213))
        self.screen.get_display().blit(levelText, levelText_rect)

    def showBuyData(self):
        self.upgradeButton_rect = pygame.Rect(((self.screen_size[0] - self.upgradeButton_width) // 2)+self.upgradeButton_width//4+70, 610, self.upgradeButton_width, self.upgradeButton_height)

        self.screen.get_display().blit(self.upgradeButton_image, self.upgradeButton_rect)
        price = 4000
        priceText = self.font.render(str(price), True, (0,0,0))
        priceText_rect = priceText.get_rect(topleft=(self.upgradeButton_rect.centerx-65, self.upgradeButton_rect.centery-13))

        self.moneyIcon_rect.center = (835, self.upgradeButton_rect.centery+1)

        self.screen.get_display().blit(priceText, priceText_rect)
        self.screen.get_display().blit(self.moneyIcon_image, self.moneyIcon_rect)




    def showDestination(self, destList):
        # destList est une liste de groupe de tourist
        for i in range(len(destList)):
            # destList[i].destination est un airport

            grpNb= self.fontMedium.render(str(destList[i].population), True, (0,0,0))
            grpNb_rect = grpNb.get_rect(center=(528, 344 + i*81))
            self.screen.get_display().blit(grpNb, grpNb_rect)
            
            grpDest = self.fontLittle.render(destList[i].destination.name.replace("Airport", "").replace("International", ""), True, (0,0,0))
            grpDest_rect = grpDest.get_rect(topleft=(590, 320 + i*81))
            self.screen.get_display().blit(grpDest, grpDest_rect)


    def showEmojiProportionRemplissage(self):
        proportion = self.airport.getProportionRemplissage()

        emoji_image = self.emoji_imageList[0]

        if proportion > 10/12:
           
            emoji_image = self.emoji_imageList[2]

        elif proportion > 7/12:
 
            emoji_image = self.emoji_imageList[1]
 
        else :
        
            emoji_image = self.emoji_imageList[0]

        emoji_image_rect = pygame.Rect(756, 100,self.emoji_size, self.emoji_size)
        self.screen.get_display().blit(emoji_image, emoji_image_rect)



    def showProportionRemplissage(self):
        proportion = self.airport.getProportionRemplissage()

        progress_image = self.progress_imageList[0]

        if proportion > 11/12:
            progress_image = self.progress_imageList[11]
        elif proportion > 10/12:
            progress_image = self.progress_imageList[10]
        elif proportion > 9/12:
            progress_image = self.progress_imageList[9]
        elif proportion > 8/12:
            progress_image = self.progress_imageList[8]
        elif proportion > 7/12:
            progress_image = self.progress_imageList[7]
        elif proportion > 6/12:
            progress_image = self.progress_imageList[6]
        elif proportion > 5/12:
            progress_image = self.progress_imageList[5]
        elif proportion > 4/12:
            progress_image = self.progress_imageList[4]
        elif proportion > 3/12:
            progress_image = self.progress_imageList[3]
        elif proportion > 2/12:
            progress_image = self.progress_imageList[2]
        elif proportion > 1/12:
            progress_image = self.progress_imageList[1]
        else :
            progress_image = self.progress_imageList[0]
    
        progress_image_rect = pygame.Rect((self.screen_size[0] - self.progress_width) // 2, 535,self.progress_width, self.progress_height)
        
        proportionText = self.font.render(f"{self.airport.population} / {self.airport.capacity}", True, (255,255,255))
        proportionText_rect = proportionText.get_rect(center=(progress_image_rect.centerx, progress_image_rect.centery - 4))

        self.screen.get_display().blit(progress_image, progress_image_rect)
        self.screen.get_display().blit(proportionText, proportionText_rect)



    def handle_button(self, mouse_pos):
        

        #if self.close_button_rect.collidepoint(mouse_pos): # si collision avec le bouton rouge
        #    self.show = False
        #    return True
        if not self.backgroud_rect.collidepoint(mouse_pos): # si pas de collision avec le bg
            self.show = False

        elif self.btnPage1_rect.collidepoint(mouse_pos):
            self.bg_image = self.bg1_image
            self.onglet = 1

        elif self.btnPage2_rect.collidepoint(mouse_pos):
            self.bg_image = self.bg2_image
            self.onglet = 2

        elif self.upgradeButton_rect.collidepoint(mouse_pos):
            self.airport.upgrade()


    
    def update(self):
        if self.show:
            self.draw()