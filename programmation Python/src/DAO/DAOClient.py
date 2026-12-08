from mysql.connector import Error
from DAO.DAOSession import DAOSession 
from domaine.Client import Client # type: ignore

class DAOClient:
    unique_instance = None

    @staticmethod
    def get_instance():
        if DAOClient.unique_instance is None:
            DAOClient.unique_instance = DAOClient()
        return DAOClient.unique_instance

    def insert_client(self, un_client):
        sql = "INSERT INTO Client (nom, prenom, raison_sociale, adresse, tel, email, statut, type_client) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
        valeurs = (
            un_client.nom, un_client.prenom, un_client.raison_sociale, 
            un_client.adresse, un_client.tel, un_client.email, 
            un_client.statut, un_client.type_client
        )
        connection = None
        cursor = None
        try:
            DAOSession.open() 
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            cle = cursor.lastrowid
            DAOSession.close() 
            return cle
        except Error as e:
            print(f"Erreur lors de la création du client : {e}")
            if connection:
                connection.rollback()  
            return -1
        finally:
            if cursor:
                cursor.close()

    def update_client(self, un_client):
        sql = "UPDATE Client SET nom=%s, prenom=%s, raison_sociale=%s, adresse=%s, tel=%s, email=%s, statut=%s, type_client=%s WHERE id_client=%s"
        valeurs = (
            un_client.nom, un_client.prenom, un_client.raison_sociale, 
            un_client.adresse, un_client.tel, un_client.email, 
            un_client.statut, un_client.type_client, un_client.id_client
        )
        connection = None
        cursor = None
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la mise à jour du client : {e}")
            if connection:
                connection.rollback() 
            return False
        finally:
            if cursor:
                cursor.close()

    def set_all_values(self, rs):
        return Client(
            id_client=rs["id_client"], 
            nom=rs["nom"], 
            prenom=rs["prenom"], 
            raison_sociale=rs["raison_sociale"], 
            adresse=rs["adresse"], 
            tel=rs["tel"], 
            email=rs["email"], 
            statut=rs["statut"],
            type_client=rs["type_client"]
        )
    
    def get_all_clients(self):
        les_clients = []
        sql = "SELECT * FROM Client"
        connection = None
        cursor = None
        
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql)
            rs = cursor.fetchall()
            for row in rs:
                les_clients.append(self.set_all_values(row))
                
            # la ligne pour eviter les problemes de transaction
            connection.commit() 
            
        except Error as e:
            print(f"Erreur lors de la récupération des clients : {e}")
        finally:
            if cursor:
                cursor.close()
                
        return les_clients