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
        for airport in airports:
            print(airport)

        

        con.close()
        

    


