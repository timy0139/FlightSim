import sqlite3


class Sql:


    @staticmethod
    def connexion():
        con = sqlite3.connect("../SQL/DATA.db")
        cur = con.cursor()
        return con, cur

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
    def update_table(table, element, values, object_id):
        con, cur = Sql.connexion()
        cur.execute(f"UPDATE {table} SET {element}={values} WHERE id={object_id}")
        con.commit()
        con.close()

        
        

    


