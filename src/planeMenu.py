import pygame
from plane import Plane
from player import Player
import json

class PlaneMenu:
    def __init__(self, screen, plane, player, isShow=False):
        self.screen = screen
        self.plane:Plane = plane
        self.show = isShow
        self.player:Player = player

        #lecture du fichier json
        with open("game_data.json") as f:
            data = json.load(f)
        planeMenu_data = data["planeMenu"]

        self.height = int(planeMenu_data["display"]["height"])
        self.width = (self.height*112)/144

        self.screen_size = self.screen.get_size()

        self.font = pygame.font.Font(planeMenu_data["font_path"], planeMenu_data["font_sizes"]["normal"])
        self.fontLittle = pygame.font.Font(planeMenu_data["font_path"], planeMenu_data["font_sizes"]["Small"])
        self.fontMedium = pygame.font.Font(planeMenu_data["font_path"], planeMenu_data["font_sizes"]["Medium"])
        self.fontBig = pygame.font.Font(planeMenu_data["font_path"], planeMenu_data["font_sizes"]["Big"])
        self.font_bold = pygame.font.Font(planeMenu_data["font_path"], planeMenu_data["font_sizes"]["normal"])
        self.fontBig_bold = pygame.font.Font(planeMenu_data["font_path"], planeMenu_data["font_sizes"]["Big"])
        self.font_bold.set_bold(True)
        self.fontBig_bold.set_bold(True)


        self.bg_image = pygame.image.load(planeMenu_data["display"]["path"]["bg_image"]).convert_alpha()
        self.backgroud_rect = pygame.Rect((self.screen_size[0] - self.width) // 2, ((self.screen_size[1] - self.height) // 2)-10, self.width, self.height)
        self.bg_image = pygame.transform.scale(self.bg_image, (self.width, self.height))

    
        self.plane_imageList = []

        self.plane_size = int(planeMenu_data["display"]["plane_size"])

        for i in range(1,8):
            niveau = "Bonus" if i == 7 else i
            img = pygame.image.load(f"../assets/images/planes/level{niveau}.png").convert_alpha()

            self.plane_imageList.append(pygame.transform.scale(img, (self.plane_size, self.plane_size)))


        self.progress_imageList = []
        self.progress_height = int(planeMenu_data["display"]["progress_height"])
        self.progress_width = (self.progress_height*80)//16
        for i in range(1,13):
            img = pygame.image.load(f"../assets/images/progressbar_v_{i}.png").convert_alpha()
            self.progress_imageList.append(pygame.transform.scale(img, (self.progress_width, self.progress_height)))


        self.iconPopulation_image = pygame.image.load(planeMenu_data["display"]["path"]["iconPopulation_image"])
        self.iconSpeed_image = pygame.image.load(planeMenu_data["display"]["path"]["iconSpeed_image"])
        self.iconSize = int(planeMenu_data["display"]["position"]["iconSize"])

        self.iconPopulation_image = pygame.transform.scale(self.iconPopulation_image, (self.iconSize, self.iconSize))
        self.iconSpeed_image = pygame.transform.scale(self.iconSpeed_image, (self.iconSize+2, self.iconSize+2))

        self.iconPopulation_rect = pygame.Rect(530, 395, self.iconSize, self.iconSize)
        self.iconSpeed_rect = pygame.Rect(530, 440, self.iconSize, self.iconSize)


        self.moneyIcon_image = pygame.image.load(planeMenu_data["display"]["path"]["moneyIcon_image"]).convert_alpha()
        self.moneyIconSize = int(planeMenu_data["display"]["position"]["moneyIconSize"])
        self.moneyIcon_image = pygame.transform.scale(self.moneyIcon_image, (self.moneyIconSize, self.moneyIconSize))
        self.moneyIcon_rect = pygame.Rect(0, 0, self.moneyIconSize, self.moneyIconSize) 

        self.disabledUpgradeButton_image = pygame.image.load(planeMenu_data["display"]["path"]["disabledUpgradeButton_image"]).convert_alpha()
        self.upgradeButton_image = pygame.image.load(planeMenu_data["display"]["path"]["upgradeButton_image"]).convert_alpha()
        self.upgradeButton_height = int(planeMenu_data["display"]["position"]["upgradeButton_height"])

        self.gemmeIcon_image = pygame.image.load(planeMenu_data["display"]["path"]["gemmeIcon_image"])
        self.gemmeIconSize = int(planeMenu_data["display"]["position"]["gemmeIconSize"])
        self.gemmeIcon_image = pygame.transform.scale(self.gemmeIcon_image,(self.gemmeIconSize, self.gemmeIconSize))
        self.gemmeIcon_rect = pygame.Rect(0, 0, self.gemmeIconSize, self.gemmeIconSize)



        self.upgradeButton_width = self.upgradeButton_height*76/16
        self.upgradeButton_image = pygame.transform.scale(self.upgradeButton_image, (self.upgradeButton_width, self.upgradeButton_height))
        self.disabledUpgradeButton_image = pygame.transform.scale(self.disabledUpgradeButton_image, (self.upgradeButton_width, self.upgradeButton_height))


        self.upgradeButton_rect = pygame.Rect(0, 0, 0, 0)




    def showTitle(self):
        dest = ""
        if self.plane.getDirection() == 1:
            dest = self.plane.getEndAirport()
        else:
            dest = self.plane.getStartAirport()
        title = dest.name

        airportText = self.font_bold.render(title, True, (0,0,0))
        airportText_rect = airportText.get_rect(center=(self.backgroud_rect.centerx, 155))
        self.screen.get_display().blit(airportText, airportText_rect)

    def showDescription(self):
        capacity = self.plane.getCapacity()

        speed = self.plane.getSpeed()
        
        capacityText = self.font.render(str(capacity), True, (0,0,0))
        capacityText_rect = capacityText.get_rect(topleft=(583, 411))

        speedText = self.font.render(str(speed), True, (0,0,0))
        speedText_rect = speedText.get_rect(topleft=(583, 455))

        self.screen.get_display().blit(capacityText, capacityText_rect)
        self.screen.get_display().blit(speedText, speedText_rect)


        if self.plane.getLevel() < self.plane.getLevelMax():
            nextCapacity = self.plane.capacity[self.plane.getLevel()+1]
            nextSpeed = self.plane.speedIni[self.plane.getLevel()+1]

            nextCapacityText = self.font.render(str(nextCapacity), True, (11,163,78))
            nextCapacityText.set_alpha(180)
            nextCapacityText_rect = nextCapacityText.get_rect(topright=(740, 411))

            nextSpeedText = self.font.render(str(nextSpeed), True, (11,163,78))
            nextSpeedText.set_alpha(180) # pour changer l'opacité
            nextSpeedText_rect = nextSpeedText.get_rect(topright=(740, 455))

            self.screen.get_display().blit(nextCapacityText, nextCapacityText_rect)
            self.screen.get_display().blit(nextSpeedText, nextSpeedText_rect)
        







    def showPlaneImage(self):
        niveau = self.plane.getLevel()
        plane_rect = pygame.Rect(568, 248,self.plane_size,self.plane_size)
        self.screen.get_display().blit(self.plane_imageList[niveau-1], plane_rect)

    def showLevel(self):
        level = str(self.plane.getLevel())
        levelText = self.fontBig_bold.render(level, True, (0,0,0))
        levelText_rect = levelText.get_rect(center=(748, 227))
        self.screen.get_display().blit(levelText, levelText_rect)

    def showProportionRemplissage(self):
        proportion = self.plane.getProportionRemplissage()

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
    
        progress_image_rect = pygame.Rect((self.screen_size[0] - self.progress_width) // 2, 490,self.progress_width, self.progress_height)
        
        proportionText = self.font.render(f"{self.plane.getNbTourist()} / {self.plane.getCapacity()}", True, (255,255,255))
        proportionText_rect = proportionText.get_rect(center=(progress_image_rect.centerx, progress_image_rect.centery - 2))

        self.screen.get_display().blit(progress_image, progress_image_rect)
        self.screen.get_display().blit(proportionText, proportionText_rect)



    
    def showBuyData(self):
        self.upgradeButton_rect = pygame.Rect(((self.screen_size[0] - self.upgradeButton_width) // 2)+self.upgradeButton_width//4+20, 555, self.upgradeButton_width, self.upgradeButton_height)

        if self.plane.getLevel() < 6:
            self.moneyIcon_rect.center = (780, self.upgradeButton_rect.centery+1)
            price = self.plane.get_upgrade_price(self.plane.getLevel()+1)
            if self.player.get_argent() >= price:
                self.screen.get_display().blit(self.upgradeButton_image, self.upgradeButton_rect)   
            else:
                self.screen.get_display().blit(self.disabledUpgradeButton_image, self.upgradeButton_rect)  
            self.screen.get_display().blit(self.moneyIcon_image, self.moneyIcon_rect)
            
        else:
            self.gemmeIcon_rect.center = (780, self.upgradeButton_rect.centery+1)
            price = 100
            if self.player.get_gemme() >= price:
                self.screen.get_display().blit(self.upgradeButton_image, self.upgradeButton_rect)   
            else:
                self.screen.get_display().blit(self.disabledUpgradeButton_image, self.upgradeButton_rect)  
            self.screen.get_display().blit(self.gemmeIcon_image,self.gemmeIcon_rect)
            
            

        if self.player.get_argent() >= price:
            priceText = self.font.render(str(price), True, (0,0,0))
        else:
            priceText = self.font.render(str(price), True, (150,150,150)) 
        
        priceText_rect = priceText.get_rect(topleft=(self.upgradeButton_rect.centerx-70, self.upgradeButton_rect.centery-13))
        self.screen.get_display().blit(priceText, priceText_rect)


    def draw(self):
        self.screen.get_display().blit(self.bg_image, self.backgroud_rect)
        self.screen.get_display().blit(self.iconPopulation_image, self.iconPopulation_rect)
        self.screen.get_display().blit(self.iconSpeed_image, self.iconSpeed_rect)
        self.showPlaneImage()
        self.showLevel()
        self.showProportionRemplissage()
        self.showTitle()
        self.showDescription()

        if self.plane.getLevel() < self.plane.getLevelMax():
            self.showBuyData()

    def handle_button(self, mouse_pos):
        

        if self.upgradeButton_rect.collidepoint(mouse_pos) and (mouse_pos[0] > self.upgradeButton_rect.left + 39) and (mouse_pos[0] < self.upgradeButton_rect.right - 39):
  
            if self.plane.getLevel() < self.plane.getLevelMax():
                if self.plane.getLevel()<6:
                    price = self.plane.get_upgrade_price(self.plane.getLevel()+1)
                    valid = self.player.depense(price)
                    if valid:
                        self.plane.upgrade()
                        self.plane.setprogress_per_second(self.plane.calculate_progress_per_second())

                        if self.plane.getLevel() == 6:
                            self.player.win_gemme(5)
                elif self.plane.getLevel() == 6:
                    valid = self.player.loose_gemme(100)
                    if valid: 
                        self.plane.upgrade()
                        self.plane.setprogress_per_second(self.plane.calculate_progress_per_second())


        elif not self.backgroud_rect.collidepoint(mouse_pos) or (mouse_pos[0] < self.backgroud_rect.left + 58) or (mouse_pos[0] > self.backgroud_rect.right - 58) or (mouse_pos[1] < self.backgroud_rect.top + 40) or (mouse_pos[1] > self.backgroud_rect.bottom - 40): # si pas de collision avec le bg
            self.show = False


            

    def update(self):
        if self.show:
            self.draw()