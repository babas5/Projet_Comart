from mysql.connector import Error
from DAO.DAOSession import DAOSession

class DAOActivite:
    unique_instance = None

    @staticmethod
    def get_instance():
        if DAOActivite.unique_instance is None:
            DAOActivite.unique_instance = DAOActivite()
        return DAOActivite.unique_instance

    def insert_activite(self, un_act):
        sql = "INSERT INTO Activite (type_activite, date_prevue, duree_estimee, statut, id_prestation) VALUES (%s, %s, %s, %s, %s)"
        
        
        valeurs = (
            un_act.libelle, un_act.date_prevue, 
            un_act.duree, un_act.statut, un_act.num_prestation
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
            print(f"Erreur lors de la creation de lactivite : {e}")
            if connection:
                connection.rollback()   
            return -1
        finally:
            if cursor: 
                cursor.close()

    def update_activite(self, un_act):
        sql = "UPDATE Activite SET type_activite=%s, date_prevue=%s, duree_estimee=%s, statut=%s, id_prestation=%s WHERE id_activite=%s"
        valeurs = (
            un_act.libelle, un_act.date_prevue, 
            un_act.duree, un_act.statut, 
            un_act.num_prestation, un_act.code_act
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
            print(f"Erreur lors de la mise a jour de lactivite : {e}")
            if connection:
                connection.rollback() 
            return False
        finally:
            if cursor: 
                cursor.close()

    def delete_activite(self, un_act):
        sql = "DELETE FROM Activite WHERE id_activite = %s"
        connection = None
        cursor = None
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            cursor.execute(sql, (un_act.code_act,))
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur lors de la suppression de lactivite : {e}")
            if connection:
                connection.rollback() 
            return False
        finally:
            if cursor: 
                cursor.close()

    def find_activite(self, id_act):
        sql = "SELECT * FROM Activite WHERE id_activite = %s"
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_act,))
            rs = cursor.fetchone()
            connection.commit()
            if rs: 
                return self.set_all_values(rs)
            return None
        except Error as e:
            print(f"Erreur de recherche dactivite : {e}")
            return None
        finally:
            if cursor: 
                cursor.close()

    def set_all_values(self, rs):
        from domaine.Activite import Activite
        
        nom_complet = "Non assigné"
        # On récupère le nom/prenom de la table Collaborateur
        if rs.get("nom"):
            nom_complet = f"{rs['nom'].upper()} {rs.get('prenom', '')}"

        return Activite(
            code_act=rs["id_activite"], 
            libelle=rs["type_activite"], 
            date_prevue=rs["date_prevue"], 
            duree_effective=rs["duree_estimee"], 
            statut=rs["statut"], 
            num_prestation=rs["id_prestation"],
            # L'id_collaborateur vient de la table Realise 
            code_collab=rs.get("id_collaborateur"), 
            nom_collab=nom_complet
        )
        
    def update_assignation(self, id_activite, id_collab):
        # On utilise DELETE et INSERT pour écraser l'ancienne assignation si elle existe
        sql_delete = "DELETE FROM Realise WHERE id_activite = %s"
        sql_insert = "INSERT INTO Realise (id_collaborateur, id_activite) VALUES (%s, %s)"
        
        connection = None
        cursor = None
        try:
            DAOSession.open()
            connection = DAOSession.get_connection()
            cursor = connection.cursor()
            
            # On supprime l'ancien responsable pour cette tâche
            cursor.execute(sql_delete, (id_activite,))
            # On ajoute le nouveau
            cursor.execute(sql_insert, (id_collab, id_activite))
            
            connection.commit()
            DAOSession.close()
            return True
        except Error as e:
            print(f"Erreur assignation table Realise : {e}")
            if connection: connection.rollback()
            return False
        finally:
            if cursor: cursor.close()

    def select_by_prestation(self, id_prestation):
        les_activites = []
        sql = """
            SELECT a.*, c.nom, c.prenom 
            FROM Activite a
            LEFT JOIN Realise r ON a.id_activite = r.id_activite
            LEFT JOIN Collaborateur c ON r.id_collaborateur = c.id_collaborateur
            WHERE a.id_prestation = %s
        """
        connection = None
        cursor = None
        try:
            connection = DAOSession.get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (id_prestation,))
            for row in cursor.fetchall():
                les_activites.append(self.set_all_values(row))
            connection.commit()
        except Error as e:
            print(f"Erreur recherche activites : {e}")
        finally:
            if cursor: cursor.close()
        return les_activites