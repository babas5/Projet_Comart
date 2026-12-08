from mysql.connector import Error
from DAO.DAOSession import DAOSession

class DAOCollaborateur:
    unique_instance = None

    @staticmethod
    def get_instance():
        if DAOCollaborateur.unique_instance is None:
            DAOCollaborateur.unique_instance = DAOCollaborateur()
        return DAOCollaborateur.unique_instance

    def insert_collaborateur(self, un_collab):
        sql = "INSERT INTO Collaborateur (nom, prenom, email, mdp) VALUES (%s, %s, %s, %s)"
        valeurs = (un_collab.nom, un_collab.prenom, un_collab.email, un_collab.mdp)
        
        connection = None
        cursor = None
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            connection.commit()
            cle = cursor.lastrowid
            DAOSession.close()
            return cle
        except Error as e:
            print(f"Erreur lors de la creation de Collaborateur : {e}")
            if connection:
                connection.rollback()   
            return -1
        finally:
            if cursor: 
                cursor.close()

    def update_collaborateur(self, un_collab):
        sql = "UPDATE Collaborateur SET nom = %s, prenom = %s, email = %s, mdp = %s WHERE id_collaborateur = %s"
        valeurs = (un_collab.nom, un_collab.prenom, un_collab.email, un_collab.mdp, un_collab.id_collaborateur)
        
        connection = None
        cursor = None
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, valeurs)
            connection.commit()
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la mise a jour de Collaborateur : {e}")
            if connection:
                connection.rollback() 
            return False
        finally:
            if cursor: 
                cursor.close()

    def delete_collaborateur(self, un_collab):
        sql = "DELETE FROM Collaborateur WHERE id_collaborateur = %s"
        
        connection = None
        cursor = None
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, (un_collab.id_collaborateur,))
            connection.commit()
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la suppression : {e}")
            if connection:
                connection.rollback() 
            return False
        finally:
            if cursor: 
                cursor.close()

    def find_collaborateur(self, id_collab):
        sql = "SELECT * FROM Collaborateur WHERE id_collaborateur = %s"
        
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_collab,))
            rs = cursor.fetchone()
            connection.commit()
            if rs: 
                return self.set_all_values(rs)
            return None
        except Error as e:
            print(f"Erreur lors de la recherche : {e}")
            return None
        finally:
            if cursor: 
                cursor.close()

    def find_by_email(self, email):
        sql = "SELECT * FROM Collaborateur WHERE email = %s"
        
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (email,))
            rs = cursor.fetchone()
            connection.commit()
            if rs: 
                return self.set_all_values(rs)
            return None
        except Error as e:
            print(f"Erreur lors de la recherche par email : {e}")
            return None
        finally:
            if cursor: 
                cursor.close()

    def email_existe(self, email):
        """Vérifie si l'email est déjà utilisé dans la base"""
        sql = "SELECT COUNT(*) as nb FROM Collaborateur WHERE email = %s"
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (email,))
            resultat = cursor.fetchone()
            return resultat['nb'] > 0
        except Error as e:
            print(f"Erreur lors de la vérification de l'email : {e}")
            return True # Par sécurité, on bloque si erreur
        finally:
            if cursor: cursor.close()

    def set_all_values(self, rs):
        # On fait l import ici pour eviter les bugs
        from domaine.Collaborateur import Collaborateur # type: ignore
        return Collaborateur(
            nom=rs["nom"], 
            prenom=rs["prenom"], 
            email=rs["email"], 
            mdp=rs["mdp"],
            id_collaborateur=rs["id_collaborateur"]
        )
    
    def get_all_collaborateurs(self):
        sql = "SELECT * FROM Collaborateur"
        connection = None
        cursor = None
        liste_collabs = []
        try:
            DAOSession.open() 
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql)
            resultats = cursor.fetchall()
            connection.commit()
            
            for rs in resultats:
                liste_collabs.append(self.set_all_values(rs))
                
            return liste_collabs
        except Error as e:
            print(f"Erreur lors de la récupération des collaborateurs : {e}")
            return []
        finally:
            if cursor: cursor.close()