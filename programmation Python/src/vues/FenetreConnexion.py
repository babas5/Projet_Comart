import tkinter as tk
from tkinter import messagebox

from DAO.DAOCollaborateur import DAOCollaborateur # type: ignore
from domaine.SessionEmploye import SessionEmploye # type: ignore

import hashlib # pour hasher le mdp

class FenetreConnexion(tk.Toplevel):
    def __init__(self, fenetre_principale):
        super().__init__(fenetre_principale)
        self.fenetre_principale = fenetre_principale
        
        self.title("Connexion ComArt")
        self.geometry("300x250")
        
        # on force la fenetre a se mettre devant
        self.deiconify()
        self.lift()
        self.focus_force()
        
        # on bloque la grosse fenetre derriere pour forcer la connexion
        self.transient(fenetre_principale)
        self.grab_set()
        
        # si le mec clique sur la croix rouge ca ferme tout le programme
        self.protocol("WM_DELETE_WINDOW", self.fermer_appli)
        
        tk.Label(self, text="Email de l'employé :").pack(pady=(20, 5))
        self.entree_email = tk.Entry(self)
        self.entree_email.pack()
        
        tk.Label(self, text="Mot de passe :").pack(pady=5)
        # le parametre show avec une etoile cest pour cacher le mdp
        self.entree_mdp = tk.Entry(self, show="*")
        self.entree_mdp.pack()
        
        tk.Button(self, text="Me connecter", command=self.verifier_connexion, bg="lightgreen").pack(pady=20)




    def verifier_connexion(self):
        email_tape = self.entree_email.get()
        mdp_tape = self.entree_mdp.get()

        # permet de hacher le mdp qui est entré en clair
        mdp_hache = hashlib.sha256(mdp_tape.encode()).hexdigest() # https://www.w3schools.com/python/ref_module_hashlib.asp
        
        # on demande a la base de donnees de trouver le mec
        dao = DAOCollaborateur.get_instance()
        employe_trouve = dao.find_by_email(email_tape)
        
        # on verifie si il existe et si le mdp correspond
        if employe_trouve and employe_trouve.mdp == mdp_hache:
            # on sauvegarde son id pour lutiliser plus tard
            SessionEmploye.id_connecte = employe_trouve.id_collaborateur
            
            # on ferme la petite fenetre et on affiche la grande
            self.destroy()
            self.fenetre_principale.deiconify()
        else:
            messagebox.showerror("Erreur", "Email ou mot de passe faux.")

    def fermer_appli(self):
        # fonction pour tout tuer si on ferme la fenetre
        self.fenetre_principale.destroy()