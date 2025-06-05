import sqlite3


class Sql:
    @staticmethod
    def connexion():
        con = sqlite3.connect("../SQL/save.db")
        cur = con.cursor()
