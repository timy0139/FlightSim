import pygame
import utils
class Notification:
    def __init__(self, screen, type, texts, animationStatus, *args):
        self.screen = screen
        self.allText = texts

        self.args = args

        # si type = airport_full
        # args 0 = airport
        #args 1 = map

        self.textTitle= texts[0].get("Titre", None) # si on a un titre, sinon on met a None

        self.text = texts[0]["Texte"]
        #self.otherText=args # args c'est la suite, l'utilisateur peut entrer un nombre de texte infini et ca les mets la

        self.type = type


        self.textList = self.text.split("\n") # le texte selectionné ou on split par \n
        self.text = self.text.replace("\n", "")

        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 18)
        self.little_font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 16)


        self.width = 144*4
        self.height = self.width*42/144
        self.bg_image = pygame.image.load("../assets/images/hud/designBoxNotif.png").convert_alpha()
        self.bg_xpos = 0
        self.backgroud_rect = pygame.Rect(-500, (utils.SCREEN_HEIGHT - self.height), self.width, self.height)
        self.bg_image = pygame.transform.scale(self.bg_image, (self.width, self.height))

        self.iconSize = 64
        self.nextTextIcon_image = pygame.image.load("../assets/images/nextTextIcon.png").convert_alpha()
        self.nextTextIcon_rect = pygame.Rect(self.bg_xpos+500, (utils.SCREEN_HEIGHT - 70), self.iconSize, self.iconSize)
        self.nextTextIcon_image = pygame.transform.scale(self.nextTextIcon_image, (self.iconSize, self.iconSize))

        self.delta_time = 0.0
        self.textShowIndex = 0 # comme on affiche petit a petit, on veut l'index qu'on veut afficher 
        self.listeText_show=None # le texte qu'on doit afficher a l'instant t

        self.page = 1 # si il y a plusieurs texte a afficher
        # la page est changé quand on clique sur la notification

        self.show = True # cette valeur = False quand on veut supprimer la notification

        self.notification_timer = 0
        self.duration = 10.0

        # variable animation
        self.animationStatus = animationStatus# 1 = apparition -1 = disparition 2 (apparition quand il y a les stats) -2 (disparition avec stat)
        self.animationProgress = 0.0


        # variable spritesheet
        self.spritesheet = pygame.image.load("../assets/graphics/personnageNotif.png").convert_alpha()
        self.spritesheet_size = 32
        self.char_speak_frames = []
        self.char_wait_frames = []
        self.char_speak_index = 0
        self.char_wait_index = 0
        self.char_anim_timer = 0.0
        self.char_anim_delay_speak = 0.1
        self.char_anim_delay_wait = 0.3

        self.head_size = 96

        for i in range(10):
            frame_speak = self.spritesheet.subsurface(pygame.Rect(i * self.spritesheet_size, 0, self.spritesheet_size, self.spritesheet_size))
            self.char_speak_frames.append(pygame.transform.scale(frame_speak, (self.head_size, self.head_size)))

            frame_wait = self.spritesheet.subsurface(pygame.Rect(i * self.spritesheet_size, self.spritesheet_size, self.spritesheet_size, self.spritesheet_size))
            self.char_wait_frames.append(pygame.transform.scale(frame_wait, (self.head_size, self.head_size)))


        self.char_rect = pygame.Rect(self.bg_xpos + 15, utils.SCREEN_HEIGHT - self.height+5, self.head_size, self.head_size)
        
        # bouton de skip
        self.skipButton_image = pygame.image.load("../assets/images/hud/skipButton.png")
        self.skipButton_width = 38*2
        self.skipButton_height = 16*self.skipButton_width/38
        self.skipButton_image = pygame.transform.scale(self.skipButton_image, (self.skipButton_width, self.skipButton_height))

        #
        self.skipButton_rect = pygame.Rect(self.bg_xpos + 490, utils.SCREEN_HEIGHT - self.height+2, self.skipButton_width, self.skipButton_height)

        self.skip_text = self.little_font.render("Skip", True, (0, 0, 0))  
        self.skip_text_rect = self.skip_text.get_rect()
        self.skip_text_rect.center = self.skipButton_rect.center

        # variables pour l'animation quand on clique sur une notif qui dit qu'un aeroport est plein
        self.wantGoToAirport = False # pour savoir si on veut faire l'animation vers l'aeroport plein, si de type airport_full
        self.animationWantGoToAirportProgress = 0.0
        self.initCo = (0,0)
        self.finalCo = (0,0)
        self.initZoom = 0
        self.finalZoom = 3

    def getNotification_timer(self):
        return self.notification_timer
    
    def getDuration(self):
        return self.duration 
 
    def getType(self):
        return self.type
    def setShow(self, val):
        self.show = val

    def getShow(self):
        return self.show
    def getPage(self):
        return self.page
    
    def setAnimationStatus(self, val):
        self.animationStatus = val

    def getAnimationStatus(self):
        return self.animationStatus
    
    def setPage(self, val):
        self.page = val
        self.textShowIndex=0
        if self.page <= len(self.allText): # si il y a une page, on l'affiche
            self.text = self.allText[self.page-1]["Texte"]
            self.textList = self.text.split("\n")
            self.text = self.text.replace("\n", "")

            self.textTitle= self.allText[self.page-1].get("Titre", None) 

        else: # sinon on supprime la notification
            self.animationStatus = -1

    
    def incrementPage(self):
        self.page +=1
        self.textShowIndex=0
        if self.page <= len(self.allText): # si il y a une page, on l'affiche
            self.text = self.allText[self.page-1]["Texte"]
            self.textList = self.text.split("\n")
            self.text = self.text.replace("\n", "")

            self.textTitle= self.allText[self.page-1].get("Titre", None) 

        else: # sinon on supprime la notification
            self.animationStatus = -1



    def apparitionAnimation(self, init, final):
        
        animation_duration = 0.5

        self.animationProgress += self.screen.get_delta_time()/1000
        
        t = min(self.animationProgress/animation_duration, 1.0)
        t_eased = (t)**3* (5 - 2 * t) /3

        xi, xf  = init, final
        xpos = xi + (xf - xi) * t_eased
        self.bg_xpos = xpos
        self.backgroud_rect = pygame.Rect(xpos, (utils.SCREEN_HEIGHT - self.height), self.width, self.height)


        if t >= 1.0:
            self.animationStatus = 0
            self.backgroud_rect.x = final #self.bg_xpos

    def disparitionAnimation(self, init, final):
        animation_duration = 0.5

        self.animationProgress += self.screen.get_delta_time()/1000
        
        t = min(self.animationProgress/animation_duration, 1.0)
        t_eased = (t)**3* (5 - 2 * t) /3

        xi, xf  = init, final
        xpos = xi + (xf - xi) * t_eased
        self.bg_xpos = xpos
        self.backgroud_rect = pygame.Rect(xpos, (utils.SCREEN_HEIGHT - self.height), self.width, self.height)

        if t >= 1.0:
            self.show=False

        
    def drawText(self):
        #
        #  A FAIRE LE PETIT BOUTON PART PAS AVEC QUAND LA NOTIF DISPARAIT
        #

        if self.delta_time > 0.01: 
            if self.textShowIndex < len(self.text):
                self.delta_time = 0
                self.textShowIndex+=1
                self.char_anim_timer += self.screen.get_delta_time() / 1000 
                if self.char_anim_timer >= self.char_anim_delay_speak:
                    self.char_speak_index = (self.char_speak_index+1)% len(self.char_speak_frames)
                    self.char_anim_timer=0.0 

            else:
                self.char_anim_timer += self.screen.get_delta_time() / 1000 
                if self.char_anim_timer >= self.char_anim_delay_wait:
                    self.char_wait_index = (self.char_wait_index+1)% len(self.char_wait_frames)
                    self.char_anim_timer=0.0 
           
        else:
            self.delta_time += self.screen.get_delta_time()/1000

        if self.textList != self.listeText_show:
            self.char_rect = pygame.Rect(self.bg_xpos + 15, utils.SCREEN_HEIGHT - self.height+5, self.head_size, self.head_size) # copier coller de la ligne du init pour que ca mette a jour pendant l'animation ou sa supprime

            self.listeText_show = self.setListeText_show()
            self.screen.get_display().blit(self.char_speak_frames[self.char_speak_index], self.char_rect)
            self.char_wait_index=0

        else:
           
            self.char_rect = pygame.Rect(self.bg_xpos + 15, utils.SCREEN_HEIGHT - self.height+5, self.head_size, self.head_size) # copier coller de la ligne du init pour que ca mette a jour pendant l'animation ou sa supprime
            self.nextTextIcon_rect = pygame.Rect(self.bg_xpos+500, (utils.SCREEN_HEIGHT - 70), self.iconSize, self.iconSize) # pareil


            self.screen.get_display().blit(self.char_wait_frames[self.char_wait_index], self.char_rect)
            self.screen.get_display().blit(self.nextTextIcon_image, self.nextTextIcon_rect)
            self.char_speak_index=0

        for i in range(len(self.listeText_show)):
            notifText = self.font.render(self.listeText_show[i], True, (0,0,0))
            notifText_rect = notifText.get_rect(topleft=(self.bg_xpos+110, utils.SCREEN_HEIGHT - 120 + i*25))
            self.screen.get_display().blit(notifText, notifText_rect)


        
    def handle_click(self, mouse_pos):
        if self.skipButton_rect.collidepoint(mouse_pos):
            self.animationStatus = -1 # animation de fermeture

        if self.animationStatus == 0:
            
          
            if self.backgroud_rect.collidepoint(mouse_pos):
            
                if self.textList != self.listeText_show: # si on a pas fini d'afficher le texte
                    # alors on a fini
                    self.listeText_show = self.textList
                elif self.type == "airport_full":
                    
                    self.wantGoToAirport = True

                    self.initCo = self.args[1].getCameraPos()
                    self.finalCo = self.args[0].x, self.args[0].y
                    self.initZoom = self.args[1].getZoom()

                    #self.args[1].camera(self.args[0].x, self.args[0].y)
                    
                    
                else:# sinon, on passe a la page suivant
                    if self.allText[self.page-1]["Suivant"] == True:
                        self.incrementPage()
                  
                        
                        
    def goToAirportAnimation(self):
        animationDelay = 0.5
        self.animationWantGoToAirportProgress += self.screen.get_delta_time() / 1000
        xpos = self.initCo[0] + (self.finalCo[0] - self.initCo[0]) * (self.animationWantGoToAirportProgress/animationDelay)
        ypos = self.initCo[1] + (self.finalCo[1] - self.initCo[1]) * (self.animationWantGoToAirportProgress/animationDelay) 
        zoom = self.initZoom + (self.finalZoom - self.initZoom) * (self.animationWantGoToAirportProgress/animationDelay) 

        self.args[1].camera(xpos, ypos, zoom)

        if self.animationWantGoToAirportProgress/animationDelay > 1:
            self.wantGoToAirport = False
            self.animationWantGoToAirportProgress=0






    def detect_hover(self, mouse_pos):
        if self.backgroud_rect.collidepoint(mouse_pos):
            return True


    def setListeText_show(self):
        liste = []
        curseur = self.textShowIndex
        indiceMot = 0
        while curseur>0:

            if curseur >= len(self.textList[indiceMot]):
                curseur -= len(self.textList[indiceMot])
                liste.append(self.textList[indiceMot])
                indiceMot+=1
            else:
                liste.append(self.textList[indiceMot][0:curseur])
                curseur = 0
                break
        return liste
    

    def drawSkipButton(self):

        self.skipButton_rect = pygame.Rect(self.bg_xpos + 490, utils.SCREEN_HEIGHT - self.height+2, self.skipButton_width, self.skipButton_height)
        self.skip_text_rect.center = self.skipButton_rect.center

        self.screen.get_display().blit(self.skipButton_image, self.skipButton_rect)
        self.screen.get_display().blit(self.skip_text, self.skip_text_rect)


    def drawTitle(self):
        if self.textTitle:
            notifText_title = self.font.render(self.textTitle, True, (0,0,0))
            notifText_title_rect = notifText_title.get_rect(topleft=(self.bg_xpos+110, utils.SCREEN_HEIGHT - 160))
            self.screen.get_display().blit(notifText_title, notifText_title_rect)

    def draw(self):
        self.screen.get_display().blit(self.bg_image, self.backgroud_rect)

        if self.animationStatus!=1 and self.animationStatus != 3:
            self.drawText()
            self.drawTitle()
            self.drawSkipButton()
            

    def update(self):
        self.draw()

        if self.animationStatus==0:
            self.animationProgress=0.0

        elif self.animationStatus ==1:
            self.apparitionAnimation(-500, 0)
        elif self.animationStatus==-1:

           self.disparitionAnimation(self.bg_xpos, -800)
  
        elif self.animationStatus==2:
            self.apparitionAnimation(0, 308)
        elif self.animationStatus==-2:
            self.apparitionAnimation(308, 0)

        elif self.animationStatus==3:
            self.apparitionAnimation(-500, 308)
  

        if self.type == "airport_full":
            self.notification_timer += self.screen.get_delta_time() / 1000 

            if self.wantGoToAirport:
                self.goToAirportAnimation()

