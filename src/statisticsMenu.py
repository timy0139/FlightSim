import pygame
import utils
from screen import Screen
from player import Player
from airportManager import AirportManager
class StatisticsMenu():
    def __init__(self, screen, player, airportManager, show=False):
        self.screen:Screen = screen
        self.player:Player = player
        self.airportManager:AirportManager = airportManager

        # fond du menu
        self.background_height = utils.SCREEN_HEIGHT*0.95
        self.background_width = 41*self.background_height/91
        self.background_image = pygame.image.load("../assets/images/hud/statistics/designBoxSettings.png").convert_alpha()
        self.background_image = pygame.transform.scale(self.background_image, (self.background_width, self.background_height))
        self.x_pos = -self.background_width
        self.background_rect = pygame.Rect(self.x_pos, (utils.SCREEN_HEIGHT-self.background_height)//2, self.background_width, self.background_height)

        # bouton pour allumer
        self.button_size = 56
        self.open_button_image = pygame.image.load("../assets/images/hud/statistics/statisticsIcon.png").convert_alpha()
        self.open_button_image = pygame.transform.scale(self.open_button_image, (self.button_size, self.button_size))
        self.open_button_rect = pygame.Rect(self.background_width+self.x_pos+10, 10, self.button_size, self.button_size)


        self.title_font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 26)
        self.font = pygame.font.Font("../assets/fonts/PixelFont.ttf", 18)
        #Titre principal
        self.title_text = self.title_font.render("Statistiques", True, (0, 0, 0))  

        # data avion
        self.nb_avion_title_text = self.font.render("Nombre d'avion :", True, (0, 0, 0))  

        self.nbr_avion = 0
        self.nb_avion_text = self.font.render(self.traductionNombre(self.nbr_avion), True, (0, 0, 0))  

        # data ligne
        self.nb_ligne_title_text = self.font.render("Nombre de ligne :", True, (0, 0, 0))  

        self.nbr_ligne = 0
        self.nb_ligne_text = self.font.render(self.traductionNombre(self.nbr_ligne), True, (0, 0, 0))  

        # data touriste
        self.nb_touriste_title_text = self.font.render("Total touriste :", True, (0, 0, 0))  

        self.nbr_touriste = 0 # mettre sous forme 10k, M, B et quand c'est dans cette forme, faire en sorte que au hover, ca zffiche le texte exacte
        self.nb_touriste_text = self.font.render(self.traductionNombre(self.nbr_touriste), True, (0, 0, 0))  

        # data pays acheté
        self.nb_pays_achete_title_text = self.font.render("Pays acheté :", True, (0, 0, 0))  

        self.nbr_pays_achete = 0 # mettre sous forme 10k, M, B et quand c'est dans cette forme, faire en sorte que au hover, ca zffiche le texte exacte
        self.nb_pays_achete_text = self.font.render(self.traductionNombre(self.nbr_pays_achete), True, (0, 0, 0))  

        # data pays a debloquer
        self.nb_pays_a_debloquer_title_text = self.font.render("Pays à debloquer :", True, (0, 0, 0))  

        self.nbr_pays_a_debloquer = 40 - self.nbr_pays_achete
        self.nb_pays_a_debloquer_text = self.font.render(self.traductionNombre(self.nbr_pays_a_debloquer), True, (0, 0, 0))  


        # data temps de jeu
        self.temps_de_jeu_title_text = self.font.render("Temps de jeu :", True, (0, 0, 0))  

        self.temps_de_jeu = 0 # en sec
        self.temps_de_jeu_text = self.font.render(self.traductionNombre(self.temps_de_jeu), True, (0, 0, 0))  


        # data argent depense
        self.argent_depense_title_text = self.font.render("Argent depensé:", True, (0, 0, 0))  

        self.argent_depense = 0
        self.argent_depense_text = self.font.render(self.traductionNombre(self.argent_depense), True, (0, 0, 0))  

        # data argent gagné
        self.argent_gagne_title_text = self.font.render("Argent Gagné :", True, (0, 0, 0))  

        self.argent_gagne = 0
        self.argent_gagne_text = self.font.render(self.traductionNombre(self.argent_gagne), True, (0, 0, 0)) 


        # touriste arrivé a destination
        self.touriste_destination_title_text = self.font.render("Touristes arrivés", True, (0, 0, 0))  
        self.touriste_destination_title2_text = self.font.render("à destination", True, (0, 0, 0))  

        self.tourist_dest_font= pygame.font.Font("../assets/fonts/PixelFont.ttf", 20)
        self.tourist_dest_font.set_bold(True)

        self.touriste_destination = 0
        self.touriste_destination_text = self.tourist_dest_font.render(self.traductionNombre(self.touriste_destination, 3), True, (0, 0, 0)) 




        # ligne 
        self.ligne_width = self.background_width*0.75
        self.ligne_height = (self.ligne_width*5/31)*0.8

        self.ligne_image = pygame.image.load("../assets/images/hud/statistics/ligne.png").convert_alpha()
        self.ligne_image = pygame.transform.scale(self.ligne_image, (self.ligne_width, self.ligne_height))

        self.show = False

        self.animationStatus = 0 # 1 = apparition -1 = disparition, 0 = rien
        self.animationProgress = 0.0


    def getShow(self):
        return self.show

    def update_stat_text_value(self):
        nb_route, nb_plane, nb_touriste, nb_touriste_destination = self.getAirportManagerData()

        self.nbr_avion = nb_plane
        self.nbr_ligne = nb_route
        self.nbr_touriste = nb_touriste 
        self.nbr_pays_achete = self.player.get_nb_country_unlock()
        self.nbr_pays_a_debloquer = 40 - self.nbr_pays_achete
        self.temps_de_jeu = int(self.player.getTemps_de_jeu())
        self.argent_depense = self.player.getTotalDepense()
        self.argent_gagne = self.player.getTotalGain()
        self.touriste_destination = nb_touriste_destination

        self.update_text()
        self.update_rect()
       

    def update_text(self):
        self.nb_avion_text = self.font.render(self.traductionNombre(self.nbr_avion), True, (0, 0, 0)) 
        self.nb_ligne_text = self.font.render(self.traductionNombre(self.nbr_ligne), True, (0, 0, 0))  
        self.nb_touriste_text = self.font.render(self.traductionNombre(self.nbr_touriste), True, (0, 0, 0))  
        self.nb_pays_achete_text = self.font.render(self.traductionNombre(self.nbr_pays_achete), True, (0, 0, 0))  
        self.nb_pays_a_debloquer_text = self.font.render(self.traductionNombre(self.nbr_pays_a_debloquer), True, (0, 0, 0))  
        self.temps_de_jeu_text = self.font.render(self.traductionTemps(self.temps_de_jeu), True, (0, 0, 0))  
        self.argent_depense_text = self.font.render(self.traductionNombre(self.argent_depense), True, (0, 0, 0))  
        self.argent_gagne_text = self.font.render(self.traductionNombre(self.argent_gagne), True, (0, 0, 0))  
        self.touriste_destination_text = self.tourist_dest_font.render(self.traductionNombre(self.touriste_destination, 3), True, (0, 0, 0)) 


    def update_rect(self): # update pour mettre la jour la position en cas d'animation
        self.title_text_rect = self.title_text.get_rect(topleft=(self.x_pos+(self.background_width-self.title_text.get_width())//2-15,65))
        
        self.nb_avion_title_text_rect = self.nb_avion_title_text.get_rect(topleft=(self.x_pos+25,140))
        self.nb_avion_text_rect = self.nb_avion_text.get_rect(topleft=(self.nb_avion_title_text_rect.right+5,self.nb_avion_title_text_rect.top))
                   
        self.nb_ligne_title_text_rect = self.nb_ligne_title_text.get_rect(topleft=(self.x_pos+25,180))
        self.nb_ligne_text_rect = self.nb_ligne_text.get_rect(topleft=(self.nb_ligne_title_text_rect.right+5,self.nb_ligne_title_text_rect.top))

        self.nb_touriste_title_text_rect = self.nb_touriste_title_text.get_rect(topleft=(self.x_pos+25,220))
        self.nb_touriste_text_rect = self.nb_touriste_text.get_rect(topleft=(self.nb_touriste_title_text_rect.right+5,self.nb_touriste_title_text_rect.top))


        self.nb_pays_achete_title_text_rect = self.nb_pays_achete_title_text.get_rect(topleft=(self.x_pos+25,280))
        self.nb_pays_achete_text_rect = self.nb_pays_achete_text.get_rect(topleft=(self.nb_pays_achete_title_text_rect.right+5,self.nb_pays_achete_title_text_rect.top))

        self.nb_pays_a_debloquer_title_text_rect = self.nb_pays_a_debloquer_title_text.get_rect(topleft=(self.x_pos+25,320))
        self.nb_pays_a_debloquer_text_rect = self.nb_pays_a_debloquer_text.get_rect(topleft=(self.nb_pays_a_debloquer_title_text_rect.right+5,self.nb_pays_a_debloquer_title_text_rect.top))


        self.temps_de_jeu_title_text_rect = self.temps_de_jeu_title_text.get_rect(topleft=(self.x_pos+25,380))
        self.temps_de_jeu_text_rect = self.temps_de_jeu_text.get_rect(topleft=(self.temps_de_jeu_title_text_rect.right+5,self.temps_de_jeu_title_text_rect.top))

        self.argent_depense_title_text_rect = self.argent_depense_title_text.get_rect(topleft=(self.x_pos+25,420))
        self.argent_depense_text_rect = self.argent_depense_title_text.get_rect(topleft=(self.argent_depense_title_text_rect.right+5,self.argent_depense_title_text_rect.top))

        self.argent_gagne_title_text_rect = self.argent_gagne_title_text.get_rect(topleft=(self.x_pos+25,460))
        self.argent_gagne_text_rect = self.argent_gagne_title_text.get_rect(topleft=(self.argent_gagne_title_text_rect.right+5,self.argent_gagne_title_text_rect.top))

        self.touriste_destination_title_text_rect = self.touriste_destination_title_text.get_rect(topleft=(self.x_pos+(self.background_width-self.touriste_destination_title_text.get_width())//2-15,520))
        self.touriste_destination_title2_text_rect = self.touriste_destination_title2_text.get_rect(topleft=(self.x_pos+(self.background_width-self.touriste_destination_title2_text.get_width())//2-15,self.touriste_destination_title_text_rect.bottom))
        self.touriste_destination_text_rect = self.touriste_destination_text.get_rect(topleft=(self.x_pos+(self.background_width-self.touriste_destination_text.get_width())//2-15,self.touriste_destination_title2_text_rect.bottom+15))


        #lignes
        self.ligne1_rect = pygame.Rect(self.x_pos, 120, self.ligne_width, self.ligne_height)
        self.ligne2_rect = pygame.Rect(self.x_pos, 260, self.ligne_width, self.ligne_height)
        self.ligne3_rect = pygame.Rect(self.x_pos, 360, self.ligne_width, self.ligne_height)
        self.ligne4_rect = pygame.Rect(self.x_pos, 500, self.ligne_width, self.ligne_height)


    def getAirportManagerData(self):
        nb_route = 0
        nb_plane = 0
        nb_touriste = 0
        nb_touriste_destination = self.airportManager.getNombreTotalDeTouristeArriveADestination()



        for route in self.airportManager.getRoutes():
            nb_route+=1
            for plane in route.getPlanes():
                nb_plane += 1
                
                nb_touriste += plane.getNbTourist()

                
        for airport in self.airportManager.getAirports():
                nb_touriste += airport.getPopulation()

        return (nb_route, nb_plane, nb_touriste, nb_touriste_destination)

    def traductionNombre(self, nbr, decimal = 2):
        if nbr > 1000000000:
            return str(round(nbr/1000000000, decimal))+"B"
        elif nbr > 1000000:
            return str(round(nbr/1000000, decimal))+"M"
        elif nbr > 1000:
            return str(round(nbr/1000, decimal-1))+"k"
        else:
            return str(nbr)
     
    def traductionTemps(self, tps):
        jours = tps // (24 * 3600)
        tps %= (24 * 3600)

        heures = tps // 3600 
        tps %= 3600  
        minutes = tps // 60
        tps %= 60 

        if jours >=1:
            heures = "0"+str(heures) if heures < 10 else heures
            val = str(jours)+"d "+str(heures)+"h"
        elif heures >= 1:
            minutes = "0"+str(minutes) if minutes < 10 else minutes
            val = str(heures)+"h "+str(minutes)+"m"
        elif minutes >=1:
            tps = "0"+str(tps) if tps < 10 else tps
            val = str(minutes)+"m "+str(tps)+"s"
        else:
            val = str(tps)+" sec"

        return val

    
    def getAnimationStatus(self):
        return self.animationStatus

    def apparitionAnimation(self):
        animation_duration = 0.5

        self.animationProgress += self.screen.get_delta_time()/1000
        
        t = min(self.animationProgress/animation_duration, 1.0)
        t_eased = (t)**3* (5 - 2 * t) /3

        xi, xf  = -self.background_width, 0
        xpos = xi + (xf - xi) * t_eased
        self.x_pos = xpos

        self.background_rect = pygame.Rect(self.x_pos, (utils.SCREEN_HEIGHT-self.background_height)//2, self.background_width, self.background_height)
        self.open_button_rect = pygame.Rect(self.background_width+self.x_pos+10, 10, self.button_size, self.button_size)


        if t >= 1.0:
            self.animationStatus = 0
            self.background_rect = pygame.Rect(self.x_pos, (utils.SCREEN_HEIGHT-self.background_height)//2, self.background_width, self.background_height)
            self.open_button_rect = pygame.Rect(self.background_width+self.x_pos+10, 10, self.button_size, self.button_size)



    def disparitionAnimation(self):
        animation_duration = 0.5

        self.animationProgress += self.screen.get_delta_time()/1000
        
        t = min(self.animationProgress/animation_duration, 1.0)
        t_eased = (t)**3* (5 - 2 * t) /3

        xi, xf  = 0,-self.background_width
        xpos = xi + (xf - xi) * t_eased
        self.x_pos = xpos

        self.background_rect = pygame.Rect(self.x_pos, (utils.SCREEN_HEIGHT-self.background_height)//2, self.background_width, self.background_height)
        self.open_button_rect = pygame.Rect(self.background_width+self.x_pos+10, 10, self.button_size, self.button_size)

        if t >= 1.0:
            self.show=False
            self.animationStatus = 0
    

    def handle_click(self, isSkipNotifClicked, mouse_pos):
        if self.open_button_rect.collidepoint(mouse_pos):
            self.show = not self.show
            self.animationStatus = 1 if self.show else -1


        else:
            if self.show and not isSkipNotifClicked:
                self.show = False
                self.animationStatus=-1

    def detect_hover(self, mouse_pos):
        if self.open_button_rect.collidepoint(mouse_pos):
            return True
        return False

    def draw(self):
        self.screen.get_display().blit(self.open_button_image, self.open_button_rect)
        self.screen.get_display().blit(self.background_image, self.background_rect)

    def draw_title(self):
        self.screen.get_display().blit(self.title_text, self.title_text_rect)

        self.screen.get_display().blit(self.nb_avion_title_text, self.nb_avion_title_text_rect)
        self.screen.get_display().blit(self.nb_avion_text, self.nb_avion_text_rect)

        self.screen.get_display().blit(self.nb_ligne_title_text, self.nb_ligne_title_text_rect)
        self.screen.get_display().blit(self.nb_ligne_text, self.nb_ligne_text_rect)

        self.screen.get_display().blit(self.nb_touriste_title_text, self.nb_touriste_title_text_rect)
        self.screen.get_display().blit(self.nb_touriste_text, self.nb_touriste_text_rect)


        self.screen.get_display().blit(self.nb_pays_achete_title_text, self.nb_pays_achete_title_text_rect)
        self.screen.get_display().blit(self.nb_pays_achete_text, self.nb_pays_achete_text_rect)

        self.screen.get_display().blit(self.nb_pays_a_debloquer_title_text, self.nb_pays_a_debloquer_title_text_rect)
        self.screen.get_display().blit(self.nb_pays_a_debloquer_text, self.nb_pays_a_debloquer_text_rect)

        self.screen.get_display().blit(self.temps_de_jeu_title_text, self.temps_de_jeu_title_text_rect)
        self.screen.get_display().blit(self.temps_de_jeu_text, self.temps_de_jeu_text_rect)

        self.screen.get_display().blit(self.argent_depense_title_text, self.argent_depense_title_text_rect)
        self.screen.get_display().blit(self.argent_depense_text, self.argent_depense_text_rect)

        self.screen.get_display().blit(self.argent_gagne_title_text, self.argent_gagne_title_text_rect)
        self.screen.get_display().blit(self.argent_gagne_text, self.argent_gagne_text_rect)

        self.screen.get_display().blit(self.touriste_destination_title_text, self.touriste_destination_title_text_rect)
        self.screen.get_display().blit(self.touriste_destination_title2_text, self.touriste_destination_title2_text_rect)
        self.screen.get_display().blit(self.touriste_destination_text, self.touriste_destination_text_rect)

        self.screen.get_display().blit(self.ligne_image, self.ligne1_rect)
        self.screen.get_display().blit(self.ligne_image, self.ligne2_rect)
        self.screen.get_display().blit(self.ligne_image, self.ligne3_rect)
        self.screen.get_display().blit(self.ligne_image, self.ligne4_rect)







    
    def update(self):

        self.update_stat_text_value()

        self.draw()
        self.draw_title()

        if self.animationStatus==0:
            self.animationProgress=0.0

        elif self.animationStatus ==1:
            self.apparitionAnimation()
        elif self.animationStatus==-1:
            self.disparitionAnimation()