from mysql.connector import Error
from DAO.DAOSession import DAOSession

class DAOFacture:
    unique_instance = None

    @staticmethod
    def get_instance():
        if DAOFacture.unique_instance is None:
            DAOFacture.unique_instance = DAOFacture()
        return DAOFacture.unique_instance

    def insert_facture(self, un_fac):
        sql = "INSERT INTO Facture (num, date_emission, montant_total, etat, id_contrat) VALUES (%s, %s, %s, %s, %s)"
        
        valeurs = (un_fac.num, un_fac.date_emission, un_fac.montant_total, un_fac.etat, un_fac.id_contrat)
        
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            cle = cursor.lastrowid
            DAOSession.close()
            return cle
        except Error as e:
            print(f"Erreur lors de la création de la facture : {e}")
            if 'connection' in locals():
                connection.rollback()   
            return -1
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def update_facture(self, un_fac):
        sql = "UPDATE Facture SET num=%s, date_emission=%s, montant_total=%s, etat=%s, id_contrat=%s WHERE id_facture=%s"
        valeurs = (un_fac.num, un_fac.date_emission, un_fac.montant_total, un_fac.etat, un_fac.id_contrat, un_fac.id_facture)
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la mise à jour de la facture : {e}")
            if 'connection' in locals():
                connection.rollback() 
            return False
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def delete_facture(self, un_fac):
        sql = "DELETE FROM Facture WHERE id_facture = %s"
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, (un_fac.id_facture,))
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la suppression de la facture : {e}")
            if 'connection' in locals():
                connection.rollback() 
            return False
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def find_facture(self, id_fac):
        sql = "SELECT * FROM Facture WHERE id_facture = %s"
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_fac,))
            rs = cursor.fetchone()
            if rs: return self.set_all_values(rs)
            return None
        except Error as e:
            print(f"Erreur de recherche de facture : {e}")
            return None
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def select_by_contrat(self, id_contrat):
        les_factures = []
        sql = "SELECT * FROM Facture WHERE id_contrat = %s"
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_contrat,))
            for row in cursor.fetchall():
                les_factures.append(self.set_all_values(row))
        except Error as e:
            print(f"Erreur recherche facture par contrat : {e}")
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()
        return les_factures

    def set_all_values(self, rs):
        from domaine.Facture import Facture
        return Facture(
            num=rs["num"], 
            date_emission=rs["date_emission"], 
            montant_total=rs["montant_total"], 
            etat=rs["etat"], 
            id_contrat=rs["id_contrat"],
            id_facture=rs["id_facture"]
        )
    
    def get_all_factures(self):
        les_factures = []
        sql = "SELECT * FROM Facture"
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql)
            for row in cursor.fetchall():
                les_factures.append(self.set_all_values(row))
            connection.commit()
        except Error as e:
            print(f"Erreur lors de la recuperation de toutes les factures : {e}")
        finally:
            if cursor: 
                cursor.close()
        return les_factures
    
     # Fonction pour l'export CSV (Code de Surya)
    def select_pour_export_csv_client(self, id_client):
        """Récupère l'historique de facturation pour un client donné"""
        les_factures = []
        
        sql = """
            SELECT f.* FROM Facture f
            JOIN Contrat c ON f.id_contrat = c.id_contrat
            WHERE c.id_client = %s
            ORDER BY f.date_emission DESC
        """
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_client,))
            for row in cursor.fetchall():
                les_factures.append(self.set_all_values(row))
        except Error as e:
            print(f"Erreur extraction CSV Factures : {e}")
        finally:
            if cursor: cursor.close()
        return les_factures