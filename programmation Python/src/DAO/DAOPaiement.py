from mysql.connector import Error
from DAO.DAOSession import DAOSession

class DAOPaiement:
    unique_instance = None

    @staticmethod
    def get_instance():
        if DAOPaiement.unique_instance is None:
            DAOPaiement.unique_instance = DAOPaiement()
        return DAOPaiement.unique_instance

    def insert_paiement(self, un_paiement):
        sql = "INSERT INTO Paiement (date_paiement, montant, id_facture) VALUES (%s, %s, %s)"
        
        valeurs = (un_paiement.date_paiement, un_paiement.montant, un_paiement.id_facture)
        
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            cle = cursor.lastrowid
            DAOSession.close()
            return cle
        except Error as e:
            print(f"Erreur lors de la création du paiement : {e}")
            if 'connection' in locals():
                connection.rollback()   
            return -1
        finally:
            if 'cursor' in locals() and cursor: 
                cursor.close()

    def update_paiement(self, un_paiement):
        sql = "UPDATE Paiement SET date_paiement=%s, montant=%s, id_facture=%s WHERE id_paiement=%s"
        valeurs = (un_paiement.date_paiement, un_paiement.montant, un_paiement.id_facture, un_paiement.id_paiement)
        
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la mise à jour du paiement : {e}")
            if 'connection' in locals():
                connection.rollback() 
            return False
        finally:
            if 'cursor' in locals() and cursor: 
                cursor.close()

    def delete_paiement(self, un_paiement):
        sql = "DELETE FROM Paiement WHERE id_paiement = %s"
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, (un_paiement.id_paiement,))
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la suppression du paiement : {e}")
            if 'connection' in locals():
                connection.rollback() 
            return False
        finally:
            if 'cursor' in locals() and cursor: 
                cursor.close()

    def find_paiement(self, id_paiement):
        sql = "SELECT * FROM Paiement WHERE id_paiement = %s"
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_paiement,))
            rs = cursor.fetchone()
            if rs: 
                return self.set_all_values(rs)
            return None
        except Error as e:
            print(f"Erreur de recherche du paiement : {e}")
            return None
        finally:
            if 'cursor' in locals() and cursor: 
                cursor.close()

    def set_all_values(self, rs):
        from domaine.Paiement import Paiement
        return Paiement(
            date_paiement=rs["date_paiement"], 
            montant=rs["montant"], 
            id_facture=rs["id_facture"],
            id_paiement=rs["id_paiement"]
        )
    
    def select_by_facture(self, id_facture):
        les_paiements = []
        sql = "SELECT * FROM Paiement WHERE id_facture = %s"
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_facture,))
            for row in cursor.fetchall():
                les_paiements.append(self.set_all_values(row))
        except Error as e:
            print(f"Erreur recherche paiements par facture : {e}")
        finally:
            if 'cursor' in locals() and cursor: 
                cursor.close()
        return les_paiements
