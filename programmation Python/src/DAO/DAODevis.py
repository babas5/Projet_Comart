from mysql.connector import Error
from DAO.DAOSession import DAOSession
from domaine.Devis import Devis # type: ignore

class DAODevis:
    unique_instance = None

    @staticmethod
    def get_instance():
        if DAODevis.unique_instance is None:
            DAODevis.unique_instance = DAODevis()
        return DAODevis.unique_instance

    def insert_devis(self, un_devis):
        # on prepare la grosse requete avec toutes les colonnes
        sql = "INSERT INTO Devis (description, quantites_prevues_photos, quantites_prevues_videos, details_couts, prix_total, date_emission, date_validite, statut, id_client, id_collaborateur, id_contrat) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        valeurs = (
            un_devis.description, un_devis.quantites_prevues_photos, un_devis.quantites_prevues_videos,
            un_devis.details_couts, un_devis.prix_total, un_devis.date_emission,
            un_devis.date_validite, un_devis.statut, un_devis.id_client,
            un_devis.id_collaborateur, un_devis.id_contrat
        )
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            connection.commit()
            
            DAOSession.open()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            cle = cursor.lastrowid
            DAOSession.close()
            return cle
        except Error as e:
            print(f"Erreur lors de la creation du devis : {e}")
            if connection:
                connection.rollback()
            return -1
        finally:
            if cursor:
                cursor.close()

    # --- NOUVELLES FONCTIONS POUR LIRE LES DEVIS ---

    def get_devis_by_client(self, id_client):
        # va chercher tous les devis associes a un client precis
        les_devis = []
        sql = "SELECT * FROM Devis WHERE id_client = %s"
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_client,))
            rs = cursor.fetchall()
            for row in rs:
                les_devis.append(self.set_all_values(row))
            connection.commit()
        except Error as e:
            print(f"Erreur lors de la recuperation des devis : {e}")
        finally:
            if cursor:
                cursor.close()
        return les_devis

    def get_all_devis(self):
        # va chercher tous les devis de la base
        les_devis = []
        sql = "SELECT * FROM Devis"
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql)
            rs = cursor.fetchall()
            for row in rs:
                les_devis.append(self.set_all_values(row))
            connection.commit()
        except Error as e:
            print(f"Erreur lors de la recuperation des devis : {e}")
        finally:
            if cursor:
                cursor.close()
        return les_devis

    def lier_contrat(self, id_devis, id_contrat):
        # rattache le devis au contrat cree et le passe en accepte
        sql = "UPDATE Devis SET id_contrat = %s, statut = 'accepté' WHERE id_devis = %s"
        connection = None
        cursor = None
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, (id_contrat, id_devis))
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la liaison du devis au contrat : {e}")
            if connection:
                connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()

    def set_all_values(self, rs):
        return Devis(
            id_devis=rs["id_devis"], 
            description=rs["description"],
            quantites_prevues_photos=rs["quantites_prevues_photos"],
            quantites_prevues_videos=rs["quantites_prevues_videos"],
            details_couts=rs["details_couts"], 
            prix_total=rs["prix_total"],
            date_emission=rs["date_emission"], 
            date_validite=rs["date_validite"],
            statut=rs["statut"], 
            id_client=rs["id_client"],
            id_collaborateur=rs["id_collaborateur"], 
            id_contrat=rs["id_contrat"]
        )