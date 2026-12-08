from mysql.connector import Error
from DAO.DAOSession import DAOSession

class DAOContrat:
    unique_instance = None

    @staticmethod
    def get_instance():
        if DAOContrat.unique_instance is None:
            DAOContrat.unique_instance = DAOContrat()
        return DAOContrat.unique_instance

    def insert_contrat(self, un_contrat):
        sql = "INSERT INTO Contrat (date_debut, duree, nb_publication, periodicite, montant_global, conditions_paiement) VALUES (%s, %s, %s, %s, %s, %s)"
        
        valeurs = (
            un_contrat.date_debut, un_contrat.duree, un_contrat.nb_publications, 
            un_contrat.periodicite, un_contrat.montant, un_contrat.conditions_paiement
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
            print(f"Erreur lors de la creation du contrat : {e}")
            if connection:
                connection.rollback()   
            return -1
        finally:
            if cursor: 
                cursor.close()

    def update_contrat(self, un_contrat):
        sql = "UPDATE Contrat SET date_debut=%s, duree=%s, nb_publication=%s, periodicite=%s, montant_global=%s, conditions_paiement=%s WHERE id_contrat=%s"
        
        valeurs = (
            un_contrat.date_debut, un_contrat.duree, un_contrat.nb_publications, 
            un_contrat.periodicite, un_contrat.montant, un_contrat.conditions_paiement, 
            un_contrat.num_contrat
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
            print(f"Erreur lors de la mise a jour du contrat : {e}")
            if connection:
                connection.rollback() 
            return False
        finally:
            if cursor: 
                cursor.close()

    def delete_contrat(self, un_contrat):
        sql = "DELETE FROM Contrat WHERE id_contrat = %s"
        
        connection = None
        cursor = None
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, (un_contrat.id_contrat,))
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la suppression du contrat : {e}")
            if connection:
                connection.rollback() 
            return False
        finally:
            if cursor: 
                cursor.close()

    def find_contrat(self, id_contrat):
        sql = "SELECT * FROM Contrat WHERE id_contrat = %s"
        
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_contrat,))
            rs = cursor.fetchone()
            connection.commit()
            if rs: 
                return self.set_all_values(rs)
            return None
        except Error as e:
            print(f"Erreur de recherche du contrat : {e}")
            return None
        finally:
            if cursor: 
                cursor.close()

    def get_all_contrats(self):
        les_contrats = []
        sql = "SELECT * FROM Contrat"
        
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql)
            for row in cursor.fetchall():
                les_contrats.append(self.set_all_values(row))
            connection.commit()
        except Error as e:
            print(f"Erreur de recuperation des contrats : {e}")
        finally:
            if cursor: 
                cursor.close()
        return les_contrats

    def set_all_values(self, rs):
        from domaine.Contrat import Contrat 
        
        return Contrat(
            num_contrat=rs["id_contrat"], 
            date_debut=rs["date_debut"], 
            duree=rs["duree"], 
            nb_publications=rs["nb_publication"], 
            periodicite=rs["periodicite"], 
            montant=rs["montant_global"], 
            conditions_paiement=rs["conditions_paiement"],
            num_devis=None 
        )