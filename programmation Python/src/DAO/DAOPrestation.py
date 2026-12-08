from mysql.connector import Error
from DAO.DAOSession import DAOSession

class DAOPrestation:
    unique_instance = None

    @staticmethod
    def get_instance():
        if DAOPrestation.unique_instance is None:
            DAOPrestation.unique_instance = DAOPrestation()
        return DAOPrestation.unique_instance

    def insert_prestation(self, un_prest):
        sql = "INSERT INTO Prestation (libelle, nb_photos, nb_videos, date_prevue, date_effective, lieu, type_prestation, id_contrat) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
        
        valeurs = (
            un_prest.type, un_prest.nb_photos, un_prest.nb_videos, 
            un_prest.date_prevue, un_prest.date_effective, un_prest.lieu, 
            un_prest.type, un_prest.num_contrat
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
            print(f"Erreur lors de la creation de la prestation : {e}")
            if connection:
                connection.rollback()   
            return -1
        finally:
            if cursor:
                cursor.close()

    def update_prestation(self, un_prest):
        sql = "UPDATE Prestation SET libelle=%s, nb_photos=%s, nb_videos=%s, date_prevue=%s, date_effective=%s, lieu=%s, type_prestation=%s, id_contrat=%s WHERE id_prestation=%s"
        valeurs = (
            un_prest.type, un_prest.nb_photos, un_prest.nb_videos, 
            un_prest.date_prevue, un_prest.date_effective, un_prest.lieu, 
            un_prest.type, un_prest.num_contrat, un_prest.num_prestation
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
            print(f"Erreur maj prestation : {e}")
            if connection:
                connection.rollback() 
            return False
        finally:
            if cursor:
                cursor.close()

    def delete_prestation(self, un_prest):
        sql = "DELETE FROM Prestation WHERE id_prestation = %s"
        connection = None
        cursor = None
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, (un_prest.num_prestation,))
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur suppression prestation : {e}")
            if connection:
                connection.rollback() 
            return False
        finally:
            if cursor:
                cursor.close()

    def find_prestation(self, id_prest):
        sql = "SELECT * FROM Prestation WHERE id_prestation = %s"
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_prest,))
            rs = cursor.fetchone()
            connection.commit()
            if rs: 
                return self.set_all_values(rs)
            return None
        except Error as e:
            print(f"Erreur recherche prestation : {e}")
            return None
        finally:
            if cursor:
                cursor.close()

    def select_by_contrat(self, id_contrat):
        les_prests = []
        sql = "SELECT * FROM Prestation WHERE id_contrat = %s"
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_contrat,))
            for row in cursor.fetchall():
                les_prests.append(self.set_all_values(row))
            connection.commit()
        except Error as e:
            print(f"Erreur recherche prestations contrat : {e}")
        finally:
            if cursor:
                cursor.close()
        return les_prests

    def set_all_values(self, rs):
        from domaine.Prestation import Prestation 
        return Prestation(
            num_prestation=rs["id_prestation"], 
            date_prevue=rs["date_prevue"], 
            date_effective=rs["date_effective"], 
            lieu=rs["lieu"], 
            type=rs["type_prestation"], 
            nb_photos=rs["nb_photos"], 
            nb_videos=rs["nb_videos"], 
            num_contrat=rs["id_contrat"]
        )
    
    # Fonction pour l'export CSV (Code de Surya)
    def select_pour_export_csv_client(self, id_client):
        """Récupère l'historique complet des prestations pour un client donné"""
        les_prests = []
        
        sql = """
            SELECT p.* FROM Prestation p
            JOIN Contrat c ON p.id_contrat = c.id_contrat
            WHERE c.id_client = %s
            ORDER BY p.date_prevue DESC
        """
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_client,))
            for row in cursor.fetchall():
                les_prests.append(self.set_all_values(row))
        except Error as e:
            print(f"Erreur extraction CSV Prestations : {e}")
        finally:
            if cursor: cursor.close()
        return les_prests