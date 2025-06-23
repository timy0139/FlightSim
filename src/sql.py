import sqlite3


class Sql:

    #CONNEXION
    @staticmethod
    def connexion():
        con = sqlite3.connect("../SQL/DATA.db")
        cur = con.cursor()
        return con, cur


    #RECUPERATION
    @staticmethod
    def recup_airports(activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"SELECT * FROM Airports WHERE idPlayer = {activePlayer}")
        airports = cur.fetchall()
        con.close()

        return airports
    
    

    #UNLOCK
    @staticmethod
    def unlock_airport(id_airports, activePlayer):
        con,cur = Sql.connexion()
        cur.execute(f"UPDATE Airports SET Unlock=1 WHERE id={id_airports} AND idPlayer = {activePlayer}")
        con.commit()


        con.close()

    @staticmethod
    def unlock_countries(id_countries, activePlayer):
        con,cur = Sql.connexion()
        cur.execute(f"UPDATE Countries SET Unlock=1 WHERE id={id_countries} AND idPlayer = {activePlayer}")
        con.commit()
        con.close()

    @staticmethod
    def unlock_route(route, activePLayer):
        
        con, cur = Sql.connexion()
        cur.execute(f"INSERT INTO Route (Airport1, Airport2, Id, idPlayer) VALUES ({route.getDeparture().getId()}, {route.getArrival().getId()}, '{route.getId()}', {activePLayer});")
        con.commit()
        con.close()

    @staticmethod
    def newtouriste(data):
        con, cur = Sql.connexion()
        cur.executemany("INSERT INTO Touristes (Avion,Aeroport, Destination, Nombre, idPlayer) VALUES (?,?,?,?,?)",data)          
        con.commit()
        con.close()

    @staticmethod
    def unlock_plane(route, plane, activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"INSERT INTO Planes (id, route, direction, remplissage, Level, idPlayer) VALUES ('{plane.getId()}','{route.getId()}', {plane.getDir()}, {plane.getNbTourist()}, {plane.getLevel()}, {activePlayer});")
        con.commit()
        con.close()

    @staticmethod
    def save_dataplayer(player, airportManager, activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"UPDATE Player SET Money = {player.get_argent()}, Gemmes = {player.get_gemme()}, PlayTime ={player.getTemps_de_jeu()}, totalGain = {player.getTotalGain()}, totalDepense = {player.getTotalDepense()}, NbTourist = {airportManager.getNombreTotalDeTouristeArriveADestination()}, NbCountry = {player.get_nb_country_unlock()} WHERE Id = {activePlayer};")
        con.commit()
        con.close()

    #Modification
    @staticmethod
    def update_table(table, element, values, object_id, activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"UPDATE {table} SET {element}={values} WHERE id={object_id} AND idPlayer = {activePlayer}")
        con.commit()
        con.close()


    #Recuperation
    @staticmethod
    def recup_data(table, checker, values, data):
        con, cur = Sql.connexion()
        cur.execute(f"SELECT {data} FROM {table} WHERE {checker} = {values};")
        donnees = cur.fetchall()
        con.close()

        return donnees
    

    @staticmethod
    def recup_all_countries(activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"SELECT * FROM Countries WHERE IdPlayer = {activePlayer};")
        donnees = cur.fetchall()
        con.close()

        return donnees   

    @staticmethod
    def recup_countries(activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"SELECT Id FROM Countries WHERE Unlock = 1 AND IdPlayer = {activePlayer};")
        donnees = cur.fetchall()
        con.close()

        return donnees
    
    @staticmethod
    def recup_routes(activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"SELECT * FROM Route WHERE idPlayer = {activePlayer};")
        donnees = cur.fetchall()
        con.close()

        return donnees
    
    @staticmethod
    def recupPlanes(activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"SELECT * FROM Planes WHERE idPlayer = {activePlayer};")
        donnees = cur.fetchall()
        con.close()

        return donnees
    
    @staticmethod
    def recupTourists(activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"SELECT * FROM Touristes WHERE idPlayer = {activePlayer};")
        donnees = cur.fetchall()
        con.close()

        return donnees
    
    @staticmethod
    def recup_dataPlayer(activePLayer):
        con, cur = Sql.connexion()
        cur.execute(f"SELECT * FROM Player WHERE id = {activePLayer};")
        donnees = cur.fetchall()
        con.close()

        return donnees

    #RESET
    @staticmethod
    def resetRoad(activePLayer):
        con,cur = Sql.connexion()
        cur.execute(f"DELETE FROM Route WHERE idPLayer = {activePLayer};")
        con.commit()
        con.close()

    @staticmethod
    def resetAirports(activePLayer):
        con, cur = Sql.connexion()
        cur.execute(f"UPDATE Airports SET Unlock=0, Level = 0, Remplissage = 0 WHERE idPlayer = {activePLayer};")
        con.commit()
        con.close()

    @staticmethod
    def resetCountries(activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"UPDATE Countries SET Unlock = 0 Where idPlayer = {activePlayer};")
        con.commit()
        con.close()

    @staticmethod
    def resetTouristes(activePlayer):
        con, cur = Sql.connexion()
        cur.execute(f"DELETE FROM Touristes WHERE idPlayer = {activePlayer};")
        con.commit()
        con.close()

    @staticmethod
    def resetPlane(activePlayer):
        con,cur = Sql.connexion()
        cur.execute(f"DELETE FROM Planes WHERE idPlayer = {activePlayer};")
        con.commit()
        con.close()       

    def resetPlayerData(activePlayer):
        con,cur = Sql.connexion()
        cur.execute(f"UPDATE Player SET Money = 1000000, Gemmes = 0, PlayTime =0, totalGain = 0, totalDepense = 0, NbTourist = 0, NbCountry = 0 WHERE Id = {activePlayer};")
        con.commit()
        con.close()      
        

    


