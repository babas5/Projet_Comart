import csv
import tkinter as tk
from tkinter import filedialog, messagebox
import platformdirs
from DAO.DAOSession import DAOSession 


# https://docs.python.org/fr/3/library/csv.html



class Export_csv:
    


    @staticmethod
    def exporter_prestations(id_contrat):

        # https://sites.google.com/site/pythonpasapas/modules/tkinter/tkinter-dialogues/tkinter-filedialog-asksaveasfilename
        # https://platformdirs.readthedocs.io/en/latest/api.html#user-downloads-directory

        # ouvre l'explorateur de fichier pour choisir ou enregistrer le csv
        chemin_csv = filedialog.asksaveasfilename(
            initialfile = f"prestations_contrat_n°{id_contrat}", # nom de fichier proposé par défaut 
            title = "Sauvegarder l'export des prestations", # titre de la fenêtre 
            defaultextension = ".csv", # extension ajouté automatiquement
            filetypes = [("Fichiers CSV", "*.csv")], # force le csv dans le menu déroulant 
            confirmoverwrite = True, # demande confrmation avant de remplacer un fichier existant
            initialdir = platformdirs.user_downloads_dir() # chemin proposé par défaut = dans les downloads
        )


        # si on clique sur annuler ou fermer --> nom vide --> quitte le programme filedialog.asksaveasfilename
        if (chemin_csv == ""):
            return 
        
        # requête sql qui sera envoyé à la bdd pour récuperer les infos de pretations
        requete_presta = """
            SELECT 
                p.id_prestation, 
                p.libelle, 
                p.type_prestation, 
                p.date_prevue, 
                c.montant_global
            FROM Prestation p
            JOIN Contrat c ON p.id_contrat = c.id_contrat
            WHERE p.id_contrat = %s
        """

        res = []
        cursor = None

        try:
            # se co à la bdd
            DAOSession.open()
            connexion = DAOSession.get_connection()

            cursor = connexion.cursor(dictionary=True) # dictionary permet de récupérer les données sous forme de dico
            cursor.execute(requete_presta, (id_contrat,)) # cursor envoie la requete et recupère le résultat
            res = cursor.fetchall() # res récupère le résultat contenu dans cursor


            # si la liste du résultat n'est pas vide
            if (len(res)):

                # crée un fichier à l'emplacement dmd, en mode écriture --> rangé dans fichier 
                with open(chemin_csv, mode = "w", newline = "", encoding = "UTF-8") as fichier:

                    # récupère les clés de la 1ère ligne du résultat (= les noms des colonnes)
                    noms_colonnes = res[0].keys()

                    # crée l'outil pour écrire : dans le fichier, avec les colonnes, séparé par des ;
                    writer = csv.DictWriter(fichier, fieldnames = noms_colonnes, delimiter = ";")

                    # écrit les colonnes 
                    writer.writeheader()
                    
                    # écrit les données
                    writer.writerows(res)

                    # msg de confirmation
                    messagebox.showinfo("Succès", "Export CSV réussi.")

            else:
                # si la liste est vide renvoie un msg 
                messagebox.showinfo("Erreur", "Ce contrat n'a aucune prestation.")

        # affiche l'erreur s'il y en a une
        except Exception as e:
            messagebox.showerror("Erreur", f"Problème : {e}")

        # à la fin on referme le cursor si pas déjà fermé, et la bdd
        finally:
            if (cursor != None):
                cursor.close()
            DAOSession.close()










    @staticmethod
    def exporter_factures(id_contrat):

        # https://sites.google.com/site/pythonpasapas/modules/tkinter/tkinter-dialogues/tkinter-filedialog-asksaveasfilename
        # https://platformdirs.readthedocs.io/en/latest/api.html#user-downloads-directory

        # ouvre l'explorateur de fichier pour choisir ou enregistrer le csv
        chemin_csv = filedialog.asksaveasfilename(
            initialfile = f"factures_contrat_n°{id_contrat}", # nom de fichier proposé par défaut 
            title = "Sauvegarder l'export des factures", # titre de la fenêtre 
            defaultextension = ".csv", # extension ajouté automatiquement
            filetypes = [("Fichiers CSV", "*.csv")], # force le csv dans le menu déroulant 
            confirmoverwrite = True, # demande confrmation avant de remplacer un fichier existant
            initialdir = platformdirs.user_downloads_dir() # chemin proposé par défaut = dans les downloads
        )


        # si on clique sur annuler ou fermer --> nom vide --> quitte le programme filedialog.asksaveasfilename
        if (chemin_csv == ""):
            return 
        
        # requête sql qui sera envoyé à la bdd pour récuperer les infos de factures
        requete_facture = """
            SELECT 
                id_facture, 
                num AS numero_facture, 
                date_emission, 
                montant_total, 
                etat
            FROM Facture
            WHERE id_contrat = %s
        """


        res = []
        cursor = None

        try:
            # se co à la bdd
            DAOSession.open()
            connexion = DAOSession.get_connection()

            cursor = connexion.cursor(dictionary=True) # dictionary permet de récupérer les données sous forme de dico
            cursor.execute(requete_facture, (id_contrat,)) # cursor envoie la requete et recupère le résultat
            res = cursor.fetchall() # res récupère le résultat contenu dans cursor


            # si la liste du résultat n'est pas vide
            if (len(res)):

                # crée un fichier à l'emplacement dmd, en mode écriture --> rangé dans fichier 
                with open(chemin_csv, mode = "w", newline = "", encoding = "UTF-8") as fichier:

                    # récupère les clés de la 1ère ligne du résultat (= les noms des colonnes)
                    noms_colonnes = res[0].keys()

                    # crée l'outil pour écrire : dans le fichier, avec les colonnes, séparé par des ;
                    writer = csv.DictWriter(fichier, fieldnames = noms_colonnes, delimiter = ";")

                    # écrit les colonnes 
                    writer.writeheader()
                    
                    # écrit les données
                    writer.writerows(res)

                    # msg de confirmation
                    messagebox.showinfo("Succès", "Export CSV réussi.")

            else:
                # si la liste est vide renvoie un msg 
                messagebox.showinfo("Erreur", "Ce contrat n'a aucune facture.")

        # affiche l'erreur s'il y en a une
        except Exception as e:
            messagebox.showerror("Erreur", f"Problème : {e}")

        # à la fin on referme le cursor si pas déjà fermé, et la bdd
        finally:
            if (cursor != None):
                cursor.close()
            DAOSession.close()