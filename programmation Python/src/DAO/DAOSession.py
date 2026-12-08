import mysql.connector
from mysql.connector import Error 


class DAOSession:
    

    # infos de connexion (statiques)
    HOST = "127.0.0.1"
    LOGIN = "root"
    MDP = ""
    DB = "BDD_PROJET_L2S4"
    PORT = 3306
    connexion = None


    @staticmethod
    def creer_connexion():

        # essaie de créer une connexion avec les infos de connexion
        try:
            DAOSession.connexion = mysql.connector.connect(
                host = DAOSession.HOST,
                user = DAOSession.LOGIN,
                password = DAOSession.MDP,
                database = DAOSession.DB,
                port = DAOSession.PORT
            )
            if DAOSession.connexion.is_connected():
                print("Connexion à la base de données réussie")
            else:
                print("Erreur de connexion à la base de données")

        # si ca marche pas --> renvoie l'erreur
        except Error as e:
            print(f"Erreur durant la connexion à la base de données : {e}")


    # renvoie la connexion, ou la crée si elle n'existe pas encore
    @staticmethod
    def get_connection():
        if (DAOSession.connexion is None):
            DAOSession.creer_connexion()
        return DAOSession.connexion
   

    # ouvre la connexion
    @staticmethod
    def open():
        DAOSession.get_connection().start_transaction()


    # ferme la connexion
    @staticmethod
    def close():
        DAOSession.get_connection().commit()
        DAOSession.get_connection().close()
        DAOSession.connexion = None
        print("Fermeture de la connexion à la base de données")