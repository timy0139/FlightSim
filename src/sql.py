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
    def recup_airports():
        con, cur = Sql.connexion()
        cur.execute("SELECT * FROM Airports")
        airports = cur.fetchall()
        con.close()

        return airports
    
    @staticmethod
    def recup_countries():
        con, cur = Sql.connexion()
        cur.execute("SELECT * FROM Countries")
        countries = cur.fetchall()
        con.close()

        return countries
    

    #UNLOCK
    @staticmethod
    def unlock_airport(id_airports):
        con,cur = Sql.connexion()
        cur.execute(f"UPDATE Airports SET Unlock=1 WHERE id={id_airports}")
        con.commit()


        con.close()

    @staticmethod
    def unlock_countries(id_countries):
        con,cur = Sql.connexion()
        cur.execute(f"UPDATE Countries SET Unlock=1 WHERE id={id_countries}")
        con.commit()
        con.close()

    @staticmethod
    def unlock_route(route):
        
        con, cur = Sql.connexion()
        cur.execute(f"INSERT INTO Route (Airport1, Airport2, Id) VALUES ({route.getDeparture().getId()}, {route.getArrival().getId()}, '{route.getId()}');")
        con.commit()
        con.close()

    @staticmethod
    def newtouriste(data):
        con, cur = Sql.connexion()
        cur.executemany("INSERT INTO Touristes (Avion,Aeroport, Destination, Nombre) VALUES (?,?,?,?)",data)          
        con.commit()
        con.close()

    @staticmethod
    def unlock_plane(route, plane):
        con, cur = Sql.connexion()
        cur.execute(f"INSERT INTO Planes (id, route, direction, remplissage, Level) VALUES ('{plane.getId()}','{route.getId()}', {plane.getDir()}, {plane.getNbTourist()}, {plane.getLevel()});")
        con.commit()
        con.close()

    @staticmethod
    def save_dataplayer(player, airportManager):
        con, cur = Sql.connexion()
        cur.execute(f"INSERT INTO Player (Money, Gemmes, PlayTime, totalGain, totalDepense, NbTourist, NbCountry) VALUES ({player.get_argent()},{player.get_gemme()},{player.getTemps_de_jeu()}, {player.getTotalGain()},{player.getTotalDepense()},{airportManager.getNombreTotalDeTouristeArriveADestination()},{player.get_nb_country_unlock()});")
        con.commit()
        con.close()

    #Modification
    @staticmethod
    def update_table(table, element, values, object_id):
        con, cur = Sql.connexion()
        cur.execute(f"UPDATE {table} SET {element}={values} WHERE id={object_id}")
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
    def recup_routes():
        con, cur = Sql.connexion()
        cur.execute(f"SELECT * FROM Route;")
        donnees = cur.fetchall()
        con.close()

        return donnees
    
    @staticmethod
    def recupPlanes():
        con, cur = Sql.connexion()
        cur.execute(f"SELECT * FROM Planes;")
        donnees = cur.fetchall()
        con.close()

        return donnees
    
    @staticmethod
    def recupTourists():
        con, cur = Sql.connexion()
        cur.execute(f"SELECT * FROM Touristes;")
        donnees = cur.fetchall()
        con.close()

        return donnees
    
    @staticmethod
    def recup_dataPlayer():
        con, cur = Sql.connexion()
        cur.execute(f"SELECT * FROM Player;")
        donnees = cur.fetchall()
        con.close()

        return donnees

    #RESET
    @staticmethod
    def resetRoad():
        con,cur = Sql.connexion()
        cur.execute("DELETE FROM Route;")
        con.commit()
        con.close()

    @staticmethod
    def resetAirports():
        con, cur = Sql.connexion()
        cur.execute("UPDATE Airports SET Unlock=0, Level = 0, Remplissage = 0;")
        con.commit()
        con.close()

    @staticmethod
    def resetCountries():
        con, cur = Sql.connexion()
        cur.execute("UPDATE Countries SET Unlock = 0;")
        con.commit()
        con.close()

    @staticmethod
    def resetTouristes():
        con, cur = Sql.connexion()
        cur.execute("DELETE FROM Touristes;")
        con.commit()
        con.close()

    @staticmethod
    def resetPlane():
        con,cur = Sql.connexion()
        cur.execute("DELETE FROM Planes;")
        con.commit()
        con.close()       

    def resetPlayerData():
        con,cur = Sql.connexion()
        cur.execute("DELETE FROM Player;")
        con.commit()
        con.close()      
        

    


