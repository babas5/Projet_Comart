from mysql.connector import Error
from DAO.DAOSession import DAOSession
from domaine.Realise import Realise # type: ignore


class DAORealise:
    unique_instance = None

    @staticmethod
    def get_instance():
        if DAORealise.unique_instance is None:
            DAORealise.unique_instance = DAORealise()
        return DAORealise.unique_instance

    def insert_realise(self, un_realise):
        sql = "INSERT INTO Realise (id_collaborateur, id_activite) VALUES (%s, %s)"
        
        valeurs = (un_realise.id_collaborateur, un_realise.id_activite)
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            DAOSession.close()
            return True 
        except Error as e:
            print(f"Erreur lors de l'assignation du collaborateur à l'activité : {e}")
            if 'connection' in locals():
                connection.rollback()   
            return False
        finally:
            if 'cursor' in locals() and cursor: 
                cursor.close()

    def delete_realise(self, un_realise):
        sql = "DELETE FROM Realise WHERE id_collaborateur = %s AND id_activite = %s"
        valeurs = (un_realise.id_collaborateur, un_realise.id_activite)
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la suppression de l'assignation : {e}")
            if 'connection' in locals():
                connection.rollback() 
            return False
        finally:
            if 'cursor' in locals() and cursor: 
                cursor.close()

    def find_realise(self, id_collaborateur, id_activite):
        sql = "SELECT * FROM Realise WHERE id_collaborateur = %s AND id_activite = %s"
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_collaborateur, id_activite))
            rs = cursor.fetchone()
            if rs: 
                return self.set_all_values(rs)
            return None
        except Error:
            return None
        finally:
            if 'cursor' in locals() and cursor: 
                cursor.close()

    def select_by_activite(self, id_activite):
        les_realisations = []
        sql = "SELECT * FROM Realise WHERE id_activite = %s"
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_activite,))
            for row in cursor.fetchall():
                les_realisations.append(self.set_all_values(row))
        except Error:
            pass
        finally:
            if 'cursor' in locals() and cursor: 
                cursor.close()
        return les_realisations

    def select_by_collaborateur(self, id_collaborateur):
        les_realisations = []
        sql = "SELECT * FROM Realise WHERE id_collaborateur = %s"
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_collaborateur,))
            for row in cursor.fetchall():
                les_realisations.append(self.set_all_values(row))
        except Error:
            pass
        finally:
            if 'cursor' in locals() and cursor: 
                cursor.close()
        return les_realisations

    def set_all_values(self, rs):
        return Realise(id_collaborateur=rs["id_collaborateur"], id_activite=rs["id_activite"])