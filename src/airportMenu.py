import pygame
from button import Button
from airport import Airport
from player import Player
import json
class AirportMenu:
    def __init__(self, screen, airport, player):
        self.screen = screen
        self.airport:Airport|None = airport
        self.player:Player = player
        self.show = False

        #lecture du fichier json
        with open("game_data.json") as f:
            data = json.load(f)
        airportMenu_data = data["airportMenu"]

        self.width = 550
        self.height = 680

        self.background_color = tuple(airportMenu_data["colors"]["background"])
        self.close_button_color = tuple(airportMenu_data["colors"]["close_button_color"])
        self.text_color = tuple(airportMenu_data["colors"]["text_color"]) 

        self.onglet = 1
        self.page = 1 # pour si on est dans l'onglet 2
        self.numberOfRoutePerPage = 4
        self.maxPage = self.getNumberMaxOfPage()

        self.showRouteHUD = None

        self.screen_size = self.screen.get_size()

        self.font = pygame.font.Font(airportMenu_data["font_path"], airportMenu_data["font_sizes"]["normal"])
        self.fontLittle = pygame.font.Font(airportMenu_data["font_path"], airportMenu_data["font_sizes"]["Small"])
        self.fontMedium = pygame.font.Font(airportMenu_data["font_path"], airportMenu_data["font_sizes"]["Medium"])
        self.fontBig = pygame.font.Font(airportMenu_data["font_path"], airportMenu_data["font_sizes"]["Big"])
        self.font_bold = pygame.font.Font(airportMenu_data["font_path"], airportMenu_data["font_sizes"]["normal"])
        self.fontBig_bold = pygame.font.Font(airportMenu_data["font_path"], airportMenu_data["font_sizes"]["Big"])
        self.font_bold.set_bold(True)
        self.fontBig_bold.set_bold(True)

        self.star_image = pygame.image.load(airportMenu_data["display"]["path"]["star_image"]).convert_alpha()
        self.star_image_size = int(airportMenu_data["display"]["position"]["star_image_size"])
        self.star_image = pygame.transform.scale(self.star_image, (self.star_image_size, self.star_image_size))

        self.bg1_image = pygame.image.load(airportMenu_data["display"]["path"]["bg1_image"]).convert_alpha()
        self.bg2_image = pygame.image.load(airportMenu_data["display"]["path"]["bg2_image"]).convert_alpha()

        self.backgroud_rect = pygame.Rect((self.screen_size[0] - self.width) // 2, (self.screen_size[1] - self.height) // 2, self.width, self.height)
        self.bg1_image = pygame.transform.scale(self.bg1_image, (self.width, self.height))
        self.bg2_image = pygame.transform.scale(self.bg2_image, (self.width, self.height))

        self.btnPage1_rect = pygame.Rect(445, 90, 100, 75)
        self.btnPage2_rect = pygame.Rect(575, 90, 100, 75)

        self.progress_imageList = []

        # taille de l'image initial : 80*16
        self.progress_height = int(airportMenu_data["display"]["progress_height"])
        self.progress_width = (self.progress_height*80)//16
        for i in range(1,13):
            img = pygame.image.load(f"../assets/images/progressbar_v_{i}.png").convert_alpha()
            self.progress_imageList.append(pygame.transform.scale(img, (self.progress_width, self.progress_height)))

        self.emoji_imageList = []
        emoji_name = ["smile_left", "medium_left", "angry_left"]
        self.emoji_size = int(airportMenu_data["display"]["emoji_size"])
        for i in emoji_name:
            img = pygame.image.load(f"../assets/images/{i}.png").convert_alpha()
            self.emoji_imageList.append(pygame.transform.scale(img, (self.emoji_size, self.emoji_size)))

        self.isScrollButtonClicked = False

        self.plane_imageList = []
        self.plane_size = int(airportMenu_data["display"]["plane_size"])
        for i in range(1,8):
            niveau = "Bonus" if i == 7 else i
            img = pygame.image.load(f"../assets/images/planes/level{niveau}.png").convert_alpha()
            self.plane_imageList.append(pygame.transform.scale(img, (self.plane_size, self.plane_size)))

        #Les textes

        #self.close_button_size = 32
        #self.close_button_rect = pygame.Rect((self.backgroud_rect.right-self.close_button_size), (self.backgroud_rect.top-self.close_button_size+32), self.close_button_size, self.close_button_size)

        #try:
        #    self.close_button_image = pygame.image.load("../assets/images/close_button.png").convert_alpha()
        #    self.close_button_image = pygame.transform.scale(self.close_button_image, (self.close_button_size, self.close_button_size))
        #except:
        #    self.close_button_image = pygame.Surface((self.close_button_size, self.close_button_size), pygame.SRCALPHA)
        #    self.close_button_image.fill(self.close_button_color)
        self.moneyIcon_image = pygame.image.load(airportMenu_data["display"]["path"]["moneyIcon_image"]).convert_alpha()
        self.moneyIconSize = int(airportMenu_data["display"]["position"]["moneyIconSize"])
        self.moneyIcon_image = pygame.transform.scale(self.moneyIcon_image, (self.moneyIconSize, self.moneyIconSize))
        self.moneyIcon_rect = pygame.Rect(0, 0, self.moneyIconSize, self.moneyIconSize) 

        self.scrollIcon_image = pygame.image.load(airportMenu_data["display"]["path"]["scrollIcon_image"]).convert_alpha()
        self.scrollIcon_size = int(airportMenu_data["display"]["position"]["scrollIcon_size"])
        self.scrollIcon_image = pygame.transform.scale(self.scrollIcon_image, (self.scrollIcon_size, self.scrollIcon_size))

        

        self.disableButton_image = pygame.image.load("../assets/images/disabledButton.png").convert_alpha()
        self.upgradeButton_image = pygame.image.load(airportMenu_data["display"]["path"]["upgradeButton_image"]).convert_alpha()
        self.upgradeButton_height = int(airportMenu_data["display"]["position"]["upgradeButton_height"])

        self.upgradeButton_width = self.upgradeButton_height*76/16
        self.upgradeButton_image = pygame.transform.scale(self.upgradeButton_image, (self.upgradeButton_width, self.upgradeButton_height))
        self.disableButton_image  = pygame.transform.scale(self.disableButton_image , (self.upgradeButton_width, self.upgradeButton_height))


        self.boxRoute_image = pygame.image.load(airportMenu_data["display"]["path"]["boxRoute_image"]).convert_alpha()
        self.boxRoute_width = int(airportMenu_data["display"]["position"]["boxRoute_width"])
        self.boxRoute_height = (self.boxRoute_width*16)/80
        self.boxRoute_image = pygame.transform.scale(self.boxRoute_image, (self.boxRoute_width, self.boxRoute_height))

        self.route1_select_rect = pygame.Rect(0, 0, 0, 0)
        self.route2_select_rect = pygame.Rect(0, 0, 0, 0)
        self.route3_select_rect = pygame.Rect(0, 0, 0, 0)
        self.route4_select_rect = pygame.Rect(0, 0, 0, 0)


        self.upgradeButton_rect = pygame.Rect(0, 0, 0, 0)

        self.buttonDecreasePage = pygame.Rect(802, 218, 29, 29)
        self.buttonIncreasePage = pygame.Rect(802, 559, 29, 29)



        self.bg_image = self.bg1_image

    def getNumberMaxOfPage(self):
        # 1 2 3 4 5 6 7, 4
        # 1 2 3 4 => 2 3 4 5 => 3 4 5 6 => 4 5 6 7 = 4 pages max*
                # 7                             -4=3       +1 = 4
        return max(1, len(self.airport.getRoutes())-self.numberOfRoutePerPage+1)
    
    def increasePage(self):
       
        if self.page < self.maxPage:
            self.page +=1

    def decreasePage(self):

        self.page = max(1, self.page-1)

    def setOnglet(self, value):
        self.onglet = max(0, value)

    def getOnglet(self):
        return self.onglet
    
    def getIsScrollButtonClicked(self):
        return self.isScrollButtonClicked
    
    def getShowRouteHUD(self):
        return self.showRouteHUD
    
    def setIsScrollButtonClicked(self, val):
        self.isScrollButtonClicked = val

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
        price = self.airport.upgrade_price[self.airport.getLevel()+1]
        if self.player.get_argent() >= price:
            priceText = self.font.render(str(price), True, (0,0,0))
            self.screen.get_display().blit(self.upgradeButton_image, self.upgradeButton_rect)
        else:
            priceText = self.font.render(str(price), True, (150,150,150))
            self.screen.get_display().blit(self.disableButton_image, self.upgradeButton_rect)

        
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
        
        proportionText = self.font.render(f"{self.airport.population} / {self.airport.capacity[self.airport.getLevel()]}", True, (255,255,255))
        proportionText_rect = proportionText.get_rect(center=(progress_image_rect.centerx, progress_image_rect.centery - 4))

        self.screen.get_display().blit(progress_image, progress_image_rect)
        self.screen.get_display().blit(proportionText, proportionText_rect)

    
    def showRouteList(self):
        # on a un menu ou on peut scroll, on appelle la vue actuelle page qui affiche 4 route
        # si on a les 4 routes, on affiche les 4, si on en a 3, on en affiche que 3, 
        # si on en a 6, on affiche les routes 1/2/3/4 et au scroll, on affiche les routes 2/3/4/5 puis 3/4/5/6
        # ou alors on peut faire de 2 en 2, a voir dans le future
        # pour l'instant c'est de 1 en 1

        routes = self.routeAAfficher(self.airport.getRoutes(), self.page)

        for i in range(len(routes)):
            routeNameText = self.font.render(f"{routes[i].start_airport.name} - {routes[i].end_airport.name}", True, (0,0,0))
            if i == 0:
                self.route1_select_rect = pygame.Rect(463, 233+i*97, self.boxRoute_width, self.boxRoute_height)
                routeNameText_rect = routeNameText.get_rect(bottomleft=(self.route1_select_rect.left+20, self.route1_select_rect.top))
                #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), self.route1_select_rect)
                self.screen.get_display().blit(self.boxRoute_image, self.route1_select_rect)


                planes = routes[i].getPlanes()
                for j in range(len(planes)):
                    plane_image_rect = pygame.Rect(490 + j*60, 242+i*97, self.plane_size, self.plane_size)
                    planeLevel = planes[j].getLevel() # de 1 a 6
                    self.screen.get_display().blit(self.plane_imageList[planeLevel-1], plane_image_rect)

            elif i == 1:
                self.route2_select_rect = pygame.Rect(460, 233+i*97, self.boxRoute_width, self.boxRoute_height)
                routeNameText_rect = routeNameText.get_rect(bottomleft=(self.route2_select_rect.left+20, self.route2_select_rect.top))

                self.screen.get_display().blit(self.boxRoute_image, self.route2_select_rect)

                planes = routes[i].getPlanes()
                for j in range(len(planes)):
                    plane_image_rect = pygame.Rect(490 + j*60, 242+i*97, self.plane_size, self.plane_size)
                    planeLevel = planes[j].getLevel() # de 1 a 6
                    self.screen.get_display().blit(self.plane_imageList[planeLevel-1], plane_image_rect)

            elif i == 2:
                self.route3_select_rect = pygame.Rect(463, 233+i*97, self.boxRoute_width, self.boxRoute_height)
                routeNameText_rect = routeNameText.get_rect(bottomleft=(self.route3_select_rect.left+20, self.route3_select_rect.top))

                self.screen.get_display().blit(self.boxRoute_image, self.route3_select_rect)

                planes = routes[i].getPlanes()
                for j in range(len(planes)):
                    plane_image_rect = pygame.Rect(490 + j*60, 242+i*97, self.plane_size, self.plane_size)
                    planeLevel = planes[j].getLevel() # de 1 a 6
                    self.screen.get_display().blit(self.plane_imageList[planeLevel-1], plane_image_rect)


            elif i == 3:
                self.route4_select_rect = pygame.Rect(463, 233+i*97, self.boxRoute_width, self.boxRoute_height)
                routeNameText_rect = routeNameText.get_rect(bottomleft=(self.route4_select_rect.left+20, self.route4_select_rect.top))

                self.screen.get_display().blit(self.boxRoute_image, self.route4_select_rect)

                planes = routes[i].getPlanes()
                for j in range(len(planes)):
                    plane_image_rect = pygame.Rect(490 + j*60, 242+i*97, self.plane_size, self.plane_size)
                    planeLevel = planes[j].getLevel() # de 1 a 6
                    self.screen.get_display().blit(self.plane_imageList[planeLevel-1], plane_image_rect)
                    

            self.screen.get_display().blit(routeNameText, routeNameText_rect)

    def routeAAfficher(self, routeList, page):
        # si on a 7 routes 1/2/3/4/5/6/7, 
        # page = 2 et nbRoute = 3, alors on retourne 2/3/4
        # si page = 4 et nbRoute =3, alors on retourne 4/5/6
        nbRoutes = len(routeList)
        routes = []
        nbRouteAReturn = self.numberOfRoutePerPage

        startIndex = page-1
        endIndex = min(startIndex+nbRouteAReturn, nbRoutes)

        if startIndex < nbRoutes:
            routes = routeList[startIndex:endIndex]

        return routes
    

    def getRouteFromPageAndBox(self, numeroRect):
        # quand on clique sur une box de l'onglet 2, la route de cette box depend de la page donc on veut recupérer ca
        routes = self.routeAAfficher(self.airport.getRoutes(), self.page)

        return routes[numeroRect-1]

    
    def showRouteHUDAfterClickOnBox(self, numeroRect):
        route = self.getRouteFromPageAndBox(numeroRect)

        self.showRouteHUD = route
        self.show = False
    

    def showScrollBar(self):
        
        #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), self.buttonIncreasePage)
        #pygame.draw.rect(self.screen.get_display(), (255, 0, 0), self.buttonDecreasePage)

        minPos = 230
        maxPos = 521
        pos = minPos
        maxPage = self.maxPage

        if self.isScrollButtonClicked:
            pos = self.scrollIcon_rect.y  # on garde la position actuelle définie par moveScrollIcon
        else:
            pos = minPos + ((maxPos - minPos) * (self.page - 1)) / max(1, maxPage - 1)  # Position basée sur la page

        # on affiche pas si on a pas plus de 1 page, car innutile et comme ca, l'utilisateur sait si il y en a plus ou pas
        if self.maxPage > 1:
            self.scrollIcon_rect = pygame.Rect(787, pos, self.scrollIcon_size, self.scrollIcon_size) 
            self.screen.get_display().blit(self.scrollIcon_image, self.scrollIcon_rect)
        else:
            self.scrollIcon_rect = pygame.Rect(0,0,0,0)


    def moveScrollIcon(self, mouse_pos):
        minPos = 230
        maxPos = 521
        
        pos = mouse_pos[1]
        pos = min(max(minPos, pos), maxPos)
        self.scrollIcon_rect = pygame.Rect(787, pos, self.scrollIcon_size, self.scrollIcon_size) 

        page = 1 + (4 * (pos - minPos)) / (maxPos - minPos)
        self.page = max(1, min(self.maxPage, round(page)))


    def handle_button(self, mouse_pos):
        #if self.close_button_rect.collidepoint(mouse_pos): # si collision avec le bouton rouge
        #    self.show = False
        #    return True

        self.isScrollButtonClicked = False

        
        if self.btnPage1_rect.collidepoint(mouse_pos):
            self.bg_image = self.bg1_image
            self.onglet = 1
            self.page = 1

        elif self.btnPage2_rect.collidepoint(mouse_pos):
            self.bg_image = self.bg2_image
            self.onglet = 2

        elif self.upgradeButton_rect.collidepoint(mouse_pos) and (mouse_pos[0] > self.upgradeButton_rect.left + 39) and (mouse_pos[0] < self.upgradeButton_rect.right - 39):
            if self.airport.getLevel() < self.airport.getLevelMax():
                price = self.airport.upgrade_price[self.airport.getLevel()+1]
                valid = self.player.depense(price)
                if valid:
                    self.airport.upgrade()
                    if self.airport.getLevel() == 5:
                        self.player.win_gemme(5)

        

        elif self.buttonIncreasePage.collidepoint(mouse_pos):
            self.increasePage()

        elif self.buttonDecreasePage.collidepoint(mouse_pos):
            self.decreasePage()

        elif self.route1_select_rect.collidepoint(mouse_pos) and mouse_pos[0] < self.route1_select_rect.right - 20: 
            # on fait ca car il y a une petite super position entre la barre de scroll donc ca evite les probleme
            self.showRouteHUDAfterClickOnBox(1)
        elif self.route2_select_rect.collidepoint(mouse_pos) and mouse_pos[0] < self.route2_select_rect.right - 20:
            self.showRouteHUDAfterClickOnBox(2)
        elif self.route3_select_rect.collidepoint(mouse_pos) and mouse_pos[0] < self.route3_select_rect.right - 20:
            self.showRouteHUDAfterClickOnBox(3)
        elif self.route4_select_rect.collidepoint(mouse_pos) and mouse_pos[0] < self.route4_select_rect.right - 20:
            self.showRouteHUDAfterClickOnBox(4)
        


        elif not self.backgroud_rect.collidepoint(mouse_pos) or (mouse_pos[0] < self.backgroud_rect.left + 60) or (mouse_pos[0] > self.backgroud_rect.right - 60) or (mouse_pos[1] < self.backgroud_rect.top + 55) or (mouse_pos[1] > self.backgroud_rect.bottom - 55): # si pas de collision avec le bg
            self.show = False


    def handle_button_press(self, mouse_pos):
        if self.maxPage>1:
            if self.scrollIcon_rect.collidepoint(mouse_pos):
                self.isScrollButtonClicked = True
            else:
                self.isScrollButtonClicked = False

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

        elif self.onglet == 2:
            self.showRouteList()

            self.showScrollBar()
    
    def update(self):
        if self.show:
            self.draw()