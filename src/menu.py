import pygame
import sys
from button import Button
from screen import Screen
import utils
from save import Save
from load import Load
class Menu:
    def __init__(self, screen: Screen, airportManager, countryManager, player, map, activePlayer):
        self.activePlayer = activePlayer
        self.screen = screen  
        self.display = screen.get_display()
        self.clock = screen.clock
        self.map = map
        self.airportManager = airportManager
        self.countryManager = countryManager
        self.player = player
    
        self.loadingTimer = 0.0

        self.logo_image = pygame.image.load("../assets/graphics/logo/logo.png").convert_alpha()
        self.logo_size = 512
        self.logo_image = pygame.transform.scale(self.logo_image, (self.logo_size, self.logo_size))
        self.bg_position = 0
        self.logo_rect = pygame.Rect((utils.SCREEN_WIDTH-self.logo_size)//2, (utils.SCREEN_HEIGHT-self.logo_size)//2, self.logo_size, self.logo_size)

        self.BG = pygame.image.load("../assets/graphics/fond3.png").convert_alpha()
        self.bg_height = utils.SCREEN_HEIGHT
        self.bg_width = self.bg_height*3420/1024
        self.BG = pygame.transform.scale(self.BG, (self.bg_width, self.bg_height))
        self.bg_position = 0
        self.backgroud_rect = pygame.Rect(self.bg_position, 0, self.bg_width, self.bg_height)


        self.bg_pause = pygame.image.load("../assets/graphics/image.png").convert_alpha()
        self.bg_pause_height = utils.SCREEN_HEIGHT
        self.bg_pause_width = self.bg_pause_height*1820/1024
        self.bg_pause = pygame.transform.scale(self.bg_pause, (self.bg_pause_width, self.bg_pause_height))
        self.backgroud_pause_rect = pygame.Rect(0, 0, self.bg_pause_width, self.bg_pause_height)


        self.bg_save = pygame.image.load("../assets/graphics/fondSave3.png").convert_alpha()
        self.bg_save_width = utils.SCREEN_WIDTH
        self.bg_save_height = 1024*self.bg_save_width/1536
        self.bg_save = pygame.transform.scale(self.bg_save, (self.bg_save_width, self.bg_save_height))
        self.backgroud_save_rect = pygame.Rect(0, 0, self.bg_save_width, self.bg_save_height)


        self.avion_height = 255
        self.avion_width = self.avion_height*725/365
        self.avion = pygame.image.load("../assets/graphics/avionFond.png")
        self.avion = pygame.transform.scale(self.avion, (self.avion_width, self.avion_height))
        self.rotatedPlane = pygame.transform.rotate(self.avion, 0)


        self.planePosX = 375
        self.planePosY = 393
        self.avion_rect = pygame.Rect(self.planePosX ,self.planePosY, self.avion_width,self.avion_height)

        self.font_path = "../assets/fonts/font.ttf"
        self.titleFont = pygame.font.Font("../assets/fonts/font.ttf", 58)
        self.titleFont_bold = pygame.font.Font("../assets/fonts/font.ttf", 58)
        self.titleFont_bold.set_bold(True)

        self.titleText1 = self.titleFont.render("FLIGHT", True, (255,255,255))
        self.titleText3 = self.titleFont_bold.render("FLIGHT", True, (0,0,0))
        self.titleText4 = self.titleFont_bold.render("SIM", True, (0,0,0))
        self.titleText2 = self.titleFont.render("SIM", True, (255,255,255))
        self.titleText1_rect = self.titleText1.get_rect(center=(utils.SCREEN_WIDTH // 2, 70))
        self.titleText3_rect = self.titleText3.get_rect(center=(utils.SCREEN_WIDTH // 2, 70))
        self.titleText2_rect = self.titleText2.get_rect(center=(utils.SCREEN_WIDTH // 2, 145))
        self.titleText4_rect = self.titleText4.get_rect(center=(utils.SCREEN_WIDTH // 2, 145))


        self.ciel_height = 701*0.7
        self.ciel_width = self.ciel_height*3420/701
        self.ciel = pygame.image.load("../assets/graphics/ciel.png")
        self.ciel = pygame.transform.scale(self.ciel, (self.ciel_width, self.ciel_height))
        self.ciel_rect = pygame.Rect(0,0, self.ciel_width,self.ciel_height)


        self.herbe_height = 106*0.85+7
        self.herbe_width = self.herbe_height*2361/106
        self.herbepos = 0
        self.herbe = pygame.image.load("../assets/graphics/arbre.png").convert_alpha()
        self.herbe = pygame.transform.scale(self.herbe, (self.herbe_width, self.herbe_height))
        self.herbe_rect = pygame.Rect(self.herbepos,490, self.herbe_width,self.herbe_height)

        self.nuage1_height = 165*0.7
        self.nuage1_width = self.nuage1_height*355/165
        self.nuage1 = pygame.image.load("../assets/graphics/nuage1.png").convert_alpha()
        self.nuage1 = pygame.transform.scale(self.nuage1, (self.nuage1_width, self.nuage1_height))
        self.nuage1_xpos = 528 # pour l'animation
        self.nuage1_rect = pygame.Rect(self.nuage1_xpos,320, self.nuage1_width,self.nuage1_height)

        self.nuage2_height = 312*0.7
        self.nuage2_width = self.nuage2_height*490/312
        self.nuage2 = pygame.image.load("../assets/graphics/nuage2.png").convert_alpha()
        self.nuage2 = pygame.transform.scale(self.nuage2, (self.nuage2_width, self.nuage2_height))
        self.nuage2_xpos = 685 # pour l'animation
        self.nuage2_rect = pygame.Rect(self.nuage2_xpos,85, self.nuage2_width,self.nuage2_height)

        self.nuage3_height = 176*0.7
        self.nuage3_width = self.nuage3_height*447/176
        self.nuage3 = pygame.image.load("../assets/graphics/nuage3.png").convert_alpha()
        self.nuage3 = pygame.transform.scale(self.nuage3, (self.nuage3_width, self.nuage3_height))
        self.nuage3_xpos = 940
        self.nuage3_rect = pygame.Rect(self.nuage3_xpos,265, self.nuage3_width,self.nuage3_height)

        self.nuage4_height = 281*0.7
        self.nuage4_width = self.nuage4_height*457/281
        self.nuage4 = pygame.image.load("../assets/graphics/nuage4.png").convert_alpha()
        self.nuage4 = pygame.transform.scale(self.nuage4, (self.nuage4_width, self.nuage4_height))
        self.nuage4_xpos = 40
        self.nuage4_rect = pygame.Rect(self.nuage4_xpos,132, self.nuage4_width,self.nuage4_height)



        # menu de sauvegarde, initialisation
        self.font = pygame.font.Font("../assets/fonts/font.ttf", 22)
        self.saveText1 = self.font.render("Sauvergarde 1", True, (255,255,255))
        self.saveText2 = self.font.render("Sauvegarde 2", True, (255,255,255))
        self.saveText3 = self.font.render("Sauvegarde 3", True, (255,255,255))
        self.saveText1_rect = self.saveText1.get_rect(center=(215, 275))
        self.saveText2_rect = self.saveText2.get_rect(center=(640, 275))
        self.saveText3_rect = self.saveText3.get_rect(center=(1070, 275))


        self.wantPlayGameSave = None





        self.wantPlayGame = False # quand le joueur appuie sur le bouton jouer, on veut lancer une animation
        self.animationStarted = False
        self.animationProgress = 0.0 # temps depuis le temps que l'animation est a commencer
        self.animationFinish = False # quand l'animation sera fini, on voudra lancer le jeu


        #curseur personnalisé
        self.cursor_image = pygame.image.load("../assets/images/cursor.png").convert_alpha()

        self.cursor_image = pygame.transform.scale(self.cursor_image, (32, 32))  
        pygame.mouse.set_visible(False)  



        self.running = True

    def reset_animation(self):
        # on remet toutes les images a leurs emplacements intitials
        self.animationProgress = 0.0
        self.animationFinish = False
        self.bg_position = 0
        self.nuage1_xpos = 528
        self.nuage2_xpos = 685 
        self.nuage3_xpos = 940 
        self.nuage4_xpos = 40
        self.planePosX = 375
        self.planePosY = 393
        self.herbepos = 0

        self.backgroud_rect = pygame.Rect(self.bg_position, 0, self.bg_width, self.bg_height)
        self.herbe_rect = pygame.Rect(self.herbepos,490, self.herbe_width,self.herbe_height)

        self.nuage1_rect = pygame.Rect(self.nuage1_xpos,320, self.nuage1_width,self.nuage1_height)
        self.nuage2_rect = pygame.Rect(self.nuage2_xpos,85, self.nuage2_width,self.nuage2_height)
        self.nuage3_rect = pygame.Rect(self.nuage3_xpos,265, self.nuage3_width,self.nuage3_height)
        self.nuage4_rect = pygame.Rect(self.nuage4_xpos,132, self.nuage4_width,self.nuage4_height)
        self.planeRotation = 0
        self.rotatedPlane = pygame.transform.rotate(self.avion, self.planeRotation)
        self.avion_rect = pygame.Rect(self.planePosX, self.planePosY, self.avion_width,self.avion_height)

    def set_wantPlayGame(self, val):
        self.wantPlayGame = val
    
    def get_font(self, size):
        return pygame.font.Font(self.font_path, size)
    

    def loadingMenu(self):
        loadingMenu = True
        alpha = 0
        while loadingMenu:
            loading_delay = utils.SPLASH_SCREEN_DURATION
            self.loadingTimer += self.clock.get_time()/1000

            self.display.fill((235, 234, 228))

            if self.loadingTimer < utils.SPLASH_SCREEN_DURATION:
                alpha = int(255 * (self.loadingTimer / 5))
            else:
                alpha = 255

            logo_opacity = self.logo_image.copy()
            logo_opacity.set_alpha(alpha)
            self.display.blit(logo_opacity, self.logo_rect)

           

            if self.loadingTimer > loading_delay:
                loadingMenu = False
                return "run"

            
           
        
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            pygame.display.update()
            self.clock.tick(60)
               
    def run(self):

        while self.running:
            self.display.blit(self.ciel, self.ciel_rect)
            self.display.blit(self.nuage1, self.nuage1_rect)
            self.display.blit(self.nuage2, self.nuage2_rect)
            self.display.blit(self.nuage3, self.nuage3_rect)
            self.display.blit(self.nuage4, self.nuage4_rect)
            self.display.blit(self.herbe, self.herbe_rect)
            self.display.blit(self.BG, self.backgroud_rect)


            self.display.blit(self.rotatedPlane, self.avion_rect)

            MENU_MOUSE_POS = pygame.mouse.get_pos()

            
            self.screen.get_display().blit(self.titleText3, self.titleText3_rect)
            self.screen.get_display().blit(self.titleText1, self.titleText1_rect)
            self.screen.get_display().blit(self.titleText4, self.titleText4_rect)
            self.screen.get_display().blit(self.titleText2, self.titleText2_rect)

            PLAY_BUTTON = Button(image=pygame.image.load("../assets/images/buttonMenu.png"),width=300, height=300*32/112, pos=(640, 330),
                                 text_input="JOUER", font=self.get_font(26), base_color="#000000", hovering_color="#333333")
            LOAD_BUTTON = Button(image=pygame.image.load("../assets/images/buttonMenu.png"),width=300, height=300*32/112, pos=(640, 430),
                                 text_input="CHARGER", font=self.get_font(26), base_color="#000000", hovering_color="#333333")
            #OPTIONS_BUTTON = Button(image=pygame.image.load("../assets/images/buttonMenu.png"),width=300, height=300*32/112, pos=(640, 630),
            #                     text_input="OPTIONS", font=self.get_font(26), base_color="#000000", hovering_color="#333333")
            QUIT_BUTTON = Button(image=pygame.image.load("../assets/images/buttonMenu.png"), width=300, height=300*32/112, pos=(1145, 670),
                                 text_input="QUITTER", font=self.get_font(26), base_color="#000000", hovering_color="#333333")
            

            if not self.wantPlayGame:
                for button in [PLAY_BUTTON,LOAD_BUTTON, QUIT_BUTTON]:
                    button.changeColor(MENU_MOUSE_POS)
                    button.update(self.display)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1 :
                        if not self.wantPlayGame:
                            if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                                self.wantPlayGame = True
                            if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                                return "quit"
                            if LOAD_BUTTON.checkForInput(MENU_MOUSE_POS):
                                return self.load_menu(type="Load")
                        
            if self.wantPlayGame:
                self.animationPlayGame()
            if self.animationFinish and self.wantPlayGame:
                return "play"


            if not self.wantPlayGame:
                mouse_pos = (pygame.mouse.get_pos()[0]-6,pygame.mouse.get_pos()[1]-6)
                self.screen.get_display().blit(self.cursor_image, mouse_pos) 

            pygame.display.update()
            self.clock.tick(60)


    


    def animationPlayGame(self):
        if self.wantPlayGame:
            
            if self.animationProgress > utils.START_ANIMATION: # ne pas oublier de remetre a 4

                self.animationFinish = True

            self.animationProgress += self.clock.get_time()/1000
            
            t = self.animationProgress

            t_eased = (t/4)**3* (5 - 2 * t/4) # on a une courbe ease un peu personnalisé smoothstep
            # on normalise t pour pas avoir de probleme de signe

            # deplacement du fond
            self.bg_position = -1200*t_eased
            self.backgroud_rect = pygame.Rect(self.bg_position, 0, self.bg_width, self.bg_height)


            # deplacement de l'herbe
            xHerbei, xHerbef = 0, -100
            self.herbepos = xHerbei + (xHerbef - xHerbei) * t_eased
            self.herbe_rect = pygame.Rect(self.herbepos,490, self.herbe_width,self.herbe_height)


            #
            # LES NUAGES
            #
            #nuage 1
            xi_nuage1, xf_nuage1 = 528, 523
            self.nuage1_xpos = xi_nuage1 + (xf_nuage1 - xi_nuage1) * t_eased
            self.nuage1_rect = pygame.Rect(self.nuage1_xpos,320, self.nuage1_width,self.nuage1_height)

            #nuage2
            xi_nuage2, xf_nuage2 = 685, 670
            self.nuage2_xpos = xi_nuage2 + (xf_nuage2 - xi_nuage2) * t_eased
            self.nuage2_rect = pygame.Rect(self.nuage2_xpos,85, self.nuage2_width,self.nuage2_height)

            #nuage 3
            xi_nuage3, xf_nuage3 = 940, 932
            self.nuage3_xpos = xi_nuage3 + (xf_nuage3 - xi_nuage3) * t_eased
            self.nuage3_rect = pygame.Rect(self.nuage3_xpos,265, self.nuage3_width,self.nuage3_height)

            #nuage 4
            xi_nuage4, xf_nuage4 = 40, 22
            self.nuage4_xpos = xi_nuage4 + (xf_nuage4 - xi_nuage4) * t_eased
            self.nuage4_rect = pygame.Rect(self.nuage4_xpos,132, self.nuage4_width,self.nuage4_height)


            if t > 1:
                # deplacement de l'avion
                ti, tf = 1, 4
                xi, xf = 375, 1500
                yi, yf = 393, 150

                # Normalisation de t  t-tinitial/tfinal-tinit
                t_norm = (t - ti) / (tf - ti)
                t_norm = max(0, min(1, t_norm))

                t_eased = t_norm ** 2

                self.planePosX = xi + (xf - xi) * t_eased
                self.planePosY = yi + (yf - yi) * t_eased

                rotationi, rotationf = 0,6

                self.planeRotation = rotationi+ (rotationf- rotationi)*t_eased
                self.rotatedPlane = pygame.transform.rotate(self.avion, self.planeRotation)
                self.avion_rect = pygame.Rect(self.planePosX, self.planePosY, self.avion_width,self.avion_height)




    def load_menu(self,type="Load", pause=""):
        loadmenu = True
        display = self.screen.get_display()

        save_image_height=216

        save_image1_width=332
        save_image2_width=335
        save_image3_width=328

        try:     
            save1_image = pygame.image.load("../capture/save/map_photo-1.png").convert_alpha()
            save1_image = pygame.transform.scale(save1_image, (save_image1_width*2.3, save_image1_width*2.3))
            save1_image = save1_image.subsurface((60, 420, save_image1_width, save_image_height))
        except:
            save1_image = pygame.Surface((save_image1_width, save_image_height), pygame.SRCALPHA)
            save1_image.fill((0, 0, 0, 0))
        
        try:
            save2_image = pygame.image.load("../capture/save/map_photo-2.png").convert_alpha()
            save2_image = pygame.transform.scale(save2_image, (save_image2_width*2.3, save_image2_width*2.3))
            save2_image = save2_image.subsurface((60, 430, save_image2_width, save_image_height))
        except:
             save2_image = pygame.Surface((save_image2_width, save_image_height), pygame.SRCALPHA)
             save2_image.fill((0, 0, 0, 0))

        try:     
            save3_image = pygame.image.load("../capture/save/map_photo-3.png").convert_alpha()
            save3_image = pygame.transform.scale(save3_image, (save_image3_width*2.3, save_image3_width*2.3))
            save3_image = save3_image.subsurface((60, 415, save_image3_width, save_image_height))  
        except:
            save3_image = pygame.Surface((save_image3_width, save_image_height), pygame.SRCALPHA)
            save3_image.fill((0, 0, 0, 0))

        save1_image_rect = pygame.Rect(48,313, save_image1_width, save_image_height)
        save2_image_rect = pygame.Rect(472,313, save_image2_width, save_image_height)
        save3_image_rect = pygame.Rect(898,313, save_image3_width, save_image_height)

        while loadmenu == True:
            self.display.blit(self.bg_save, self.backgroud_save_rect)
            self.display.blit(self.saveText1, self.saveText1_rect)
            self.display.blit(self.saveText2, self.saveText2_rect)
            self.display.blit(self.saveText3, self.saveText3_rect)

            self.display.blit(save1_image, save1_image_rect)
            self.display.blit(save2_image, save2_image_rect)
            self.display.blit(save3_image, save3_image_rect)


            MOUSE_POS = pygame.mouse.get_pos()


            BACK_BUTTON = Button(image=pygame.image.load("../assets/images/buttonMenu.png"), width=300, height=300*32/112, pos=(135,50),
                     text_input="RETOUR", font=self.get_font(22), base_color="#000000", hovering_color="#333333")

            if type == "Load":
                LOAD_1 = Button(image=pygame.image.load("../assets/images/hud/skipButton.png"), width=190, height=180*16/38, pos=(215,580),
                        text_input="CHARGER", font=self.get_font(18), base_color="#000000", hovering_color="#333333")
                LOAD_2 = Button(image=pygame.image.load("../assets/images/hud/skipButton.png"), width=190, height=180*16/38, pos=(640,580),
                        text_input="CHARGER", font=self.get_font(18), base_color="#000000", hovering_color="#333333")
                LOAD_3 = Button(image=pygame.image.load("../assets/images/hud/skipButton.png"), width=190, height=180*16/38, pos=(1070,580),
                        text_input="CHARGER", font=self.get_font(18), base_color="#000000", hovering_color="#333333")
            else:
                LOAD_1 = Button(image=pygame.image.load("../assets/images/hud/skipButton.png"), width=240, height=180*16/38, pos=(215,580),
                        text_input="ENREGISTRER", font=self.get_font(18), base_color="#000000", hovering_color="#333333")
                LOAD_2 = Button(image=pygame.image.load("../assets/images/hud/skipButton.png"), width=240, height=180*16/38, pos=(640,580),
                        text_input="ENREGISTRER", font=self.get_font(18), base_color="#000000", hovering_color="#333333")
                LOAD_3 = Button(image=pygame.image.load("../assets/images/hud/skipButton.png"), width=240, height=180*16/38, pos=(1070,580),
                        text_input="ENREGISTRER", font=self.get_font(18), base_color="#000000", hovering_color="#333333")


            for button in [BACK_BUTTON, LOAD_1, LOAD_2, LOAD_3]:
                button.changeColor(MOUSE_POS)
                button.update(self.display)
                
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1 :
                        if BACK_BUTTON.checkForInput(MOUSE_POS):
                            loadmenu=False
                            if pause=="pause":
                                return "pause"
                            return 
                        if LOAD_1.checkForInput(MOUSE_POS):
                            loadmenu=False
                            self.wantPlayGameSave=1
                            self.wantPlayGame = True
                            if type == "Load":
                                Load.LoadData(self.countryManager, self.player, self.airportManager, self.map, self.screen, 1)
                                return "Load"
                            elif type == "Save":
                                Save.Save_all(self.airportManager, self.countryManager, self.player, 1)
                                return "Save"
                            
                        if LOAD_2.checkForInput(MOUSE_POS):
                            loadmenu=False
                            self.wantPlayGameSave=2
                            self.wantPlayGame = True
                            if type == "Load":
                                Load.LoadData(self.countryManager, self.player, self.airportManager, self.map, self.screen, 2)
                                return "Load"
                            elif type == "Save":
                                Save.Save_all(self.airportManager, self.countryManager, self.player, 2)
                                return "Save"

                        if LOAD_3.checkForInput(MOUSE_POS):
                            loadmenu=False
                            self.wantPlayGameSave=3
                            self.wantPlayGame = True
                            if type == "Load":
                                Load.LoadData(self.countryManager, self.player, self.airportManager, self.map, self.screen, 3)
                                return "Load"
                            elif type == "Save":
                                Save.Save_all(self.airportManager, self.countryManager, self.player, 3)
                                return "Save"


                
            
            mouse_pos = (pygame.mouse.get_pos()[0]-6,pygame.mouse.get_pos()[1]-6)
            self.screen.get_display().blit(self.cursor_image, mouse_pos)
            pygame.display.update()
            self.clock.tick(60)


    def pause_menu(self):
        paused = True
        display = self.screen.get_display()  # Récupère l'écran principal

        while paused:
           
            self.display.blit(self.bg_pause, self.backgroud_pause_rect)

            PAUSE_MOUSE_POS = pygame.mouse.get_pos()

            PAUSE_TEXT = self.get_font(80).render("PAUSE", True, "#ffffff")
            PAUSE_RECT = PAUSE_TEXT.get_rect(center=(640, 150))
            display.blit(PAUSE_TEXT, PAUSE_RECT)

            CONTINUE_BUTTON = Button(image=pygame.image.load("../assets/images/buttonMenu.png"),width=320, height=320*32/112, pos=(640, 280),
                                 text_input="REPRENDRE", font=self.get_font(24), base_color="#000000", hovering_color="#333333")
            LOAD_BUTTON = Button(image=pygame.image.load("../assets/images/buttonMenu.png"),width=320, height=320*32/112, pos=(640, 380),
                                 text_input="CHARGER", font=self.get_font(24), base_color="#000000", hovering_color="#333333")
            
            SAVE_BUTTON = Button(image=pygame.image.load("../assets/images/buttonMenu.png"),width=320, height=320*32/112, pos=(640, 480),
                                    text_input="SAUVEGARDER", font=self.get_font(22), base_color="#000000", hovering_color="#333333")
            BACK_TO_MENU_BUTTON = Button(image=pygame.image.load("../assets/images/buttonMenu.png"), width=320, height=300*32/112, pos=(640, 670),
                                 text_input="MENU", font=self.get_font(24), base_color="#000000", hovering_color="#333333")
            

            for button in [CONTINUE_BUTTON,LOAD_BUTTON,SAVE_BUTTON, BACK_TO_MENU_BUTTON]:
                button.changeColor(PAUSE_MOUSE_POS)
                button.update(display)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return "play"
                    elif event.key == pygame.K_ESCAPE:
                        return "play"
                    
                if event.type == pygame.MOUSEBUTTONUP:
                    
                    if event.button == 1 :
                        
                        if CONTINUE_BUTTON.checkForInput(PAUSE_MOUSE_POS):
                            return "play"
                        if BACK_TO_MENU_BUTTON.checkForInput(PAUSE_MOUSE_POS):
                            return "menu"  # Retourner au menu principal
                        if SAVE_BUTTON.checkForInput(PAUSE_MOUSE_POS):
                            #Save.Save_all(self.airportManager, self.countryManager, self.player, self.activePlayer)
                            return self.load_menu(pause="pause", type="Save")
                        if LOAD_BUTTON.checkForInput(PAUSE_MOUSE_POS):
                            #print("chargement des données")
                            #Load.LoadData(self.countryManager, self.player, self.airportManager, self.map, self.screen, self.activePlayer)
                            return self.load_menu(pause="pause", type="Load")


            
            mouse_pos = (pygame.mouse.get_pos()[0]-6,pygame.mouse.get_pos()[1]-6)
            self.screen.get_display().blit(self.cursor_image, mouse_pos)
            pygame.display.update()
            self.clock.tick(60)

    