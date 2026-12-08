import tkinter as tk
from tkinter import messagebox

from domaine.Activite import Activite # type: ignore
from DAO.DAOActivite import DAOActivite # type: ignore

class PopupActivite(tk.Toplevel):
    def __init__(self, parent, id_prestation):
        super().__init__(parent)
        self.parent = parent
        self.id_prestation = id_prestation
        
        self.title("Nouvelle Activite")
        self.geometry("300x350")
        
        self.transient(parent)
        self.grab_set()
        
        tk.Label(self, text="Type (Ex: Retouche photo) :").pack(pady=5)
        self.entree_type = tk.Entry(self)
        self.entree_type.pack()
        
        tk.Label(self, text="Date prevue (AAAA-MM-JJ) :").pack(pady=5)
        self.entree_date = tk.Entry(self)
        self.entree_date.pack()
        
        tk.Label(self, text="Duree estimee (en minutes) :").pack(pady=5)
        self.entree_duree = tk.Entry(self)
        self.entree_duree.insert(0, "60") # 1 heure par defaut
        self.entree_duree.pack()
        
        tk.Label(self, text="Statut : prévue (par defaut)").pack(pady=15)
        
        tk.Button(self, text="Enregistrer", command=self.valider, bg="lightgreen").pack(pady=10)

    def valider(self):
        type_act = self.entree_type.get()
        date_act = self.entree_date.get()
        duree_act = self.entree_duree.get()
        
        if not type_act or not date_act:
            messagebox.showerror("Erreur", "Remplis au moins le type et la date gros")
            return
            
        nouvelle_act = Activite(
            code_act=None,
            libelle=type_act,
            date_prevue=date_act,
            duree_effective=int(duree_act),
            statut="prévue", # le statut de base de mysql
            num_prestation=self.id_prestation,
            code_collab=None
        )
        
        dao = DAOActivite.get_instance()
        resultat = dao.insert_activite(nouvelle_act)
        
        if resultat != -1:
            messagebox.showinfo("Succes", "L'activite a bien ete ajoutee !")
            self.destroy()
        else:
            messagebox.showerror("Erreur", "Ca a plante dans la base de donnees")