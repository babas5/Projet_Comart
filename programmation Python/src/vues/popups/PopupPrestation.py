import tkinter as tk
from tkinter import messagebox
from domaine.Prestation import Prestation 
from DAO.DAOPrestation import DAOPrestation 

class PopupPrestation(tk.Toplevel):
    # on recoit lid du contrat pour savoir a qui lier la prestation
    def __init__(self, parent, id_du_contrat):
        super().__init__(parent)
        self.parent = parent
        self.id_du_contrat = id_du_contrat
        
        self.title("Nouvelle Prestation")
        self.geometry("300x400")
        
        # on bloque l ecran derriere
        self.transient(parent)
        self.grab_set()
        
        tk.Label(self, text="Type (Ex: Shooting, Montage) :").pack(pady=5)
        self.entree_type = tk.Entry(self)
        self.entree_type.pack()
        
        tk.Label(self, text="Date prevue (AAAA-MM-JJ) :").pack(pady=5)
        self.entree_date = tk.Entry(self)
        self.entree_date.pack()
        
        tk.Label(self, text="Lieu :").pack(pady=5)
        self.entree_lieu = tk.Entry(self)
        self.entree_lieu.pack()
        
        tk.Label(self, text="Nombre de photos (chiffre) :").pack(pady=5)
        self.entree_photos = tk.Entry(self)
        self.entree_photos.insert(0, "0") # on met 0 par defaut
        self.entree_photos.pack()
        
        tk.Label(self, text="Nombre de videos (chiffre) :").pack(pady=5)
        self.entree_videos = tk.Entry(self)
        self.entree_videos.insert(0, "0")
        self.entree_videos.pack()
        
        tk.Button(self, text="Enregistrer", command=self.valider, bg="lightgreen").pack(pady=20)

    def valider(self):
        # on recupere ce que le mec a tape
        type_prest = self.entree_type.get()
        date_p = self.entree_date.get()
        lieu_p = self.entree_lieu.get()
        nb_p = self.entree_photos.get()
        nb_v = self.entree_videos.get()
        
        # verification de base
        if not type_prest or not date_p:
            messagebox.showerror("Erreur", "Remplis au moins le type et la date gros")
            return
            
        # on cree lobjet avec les variables de tes potes
        nouvelle_prest = Prestation(
            num_prestation=None,
            date_prevue=date_p,
            date_effective=None, # on met rien pour l instant car c est pas encore fait
            lieu=lieu_p,
            type=type_prest,
            nb_photos=int(nb_p),
            nb_videos=int(nb_v),
            num_contrat=self.id_du_contrat
        )
        
        # on envoie dans mysql
        dao = DAOPrestation.get_instance()
        resultat = dao.insert_prestation(nouvelle_prest)
        
        if resultat != -1:
            messagebox.showinfo("Succes", "La prestation a bien ete ajoutee !")
            self.destroy()
        else:
            messagebox.showerror("Erreur", "Ca a plante dans la base de donnees")