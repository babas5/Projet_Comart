import tkinter as tk
from tkinter import ttk, messagebox
from DAO.DAOCollaborateur import DAOCollaborateur 
from popups.PopupCollaborateur import PopupCollaborateur 

class OngletAdmin(ttk.Frame):
    def __init__(self, container):
        super().__init__(container)
        
        self.les_collaborateurs = [] # On stocke les objets ici

        # ZONE GAUCHE : LISTE
        self.frame_liste = ttk.LabelFrame(self, text="Gestion de l'Équipe")
        self.frame_liste.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        self.listbox_collabs = tk.Listbox(self.frame_liste)
        self.listbox_collabs.pack(fill="both", expand=True, padx=10, pady=10)

        # ZONE DROITE : LES BOUTONS
        self.frame_boutons = ttk.Frame(self)
        self.frame_boutons.pack(side="right", fill="y", padx=10, pady=10)

        ttk.Button(self.frame_boutons, text="Ajouter Collaborateur", command=self.ajouter_collab).pack(fill="x", pady=10)
        ttk.Button(self.frame_boutons, text="Modifier Collaborateur", command=self.modifier_collab).pack(fill="x", pady=10)
        ttk.Button(self.frame_boutons, text="Supprimer Collaborateur", command=self.supprimer_collab).pack(fill="x", pady=40)

        # On remplit la liste direct
        self.rafraichir_liste()

    def rafraichir_liste(self):
        # On vide tout avant de remplir 
        self.listbox_collabs.delete(0, tk.END)
        dao = DAOCollaborateur.get_instance()
        
        # On récupère la liste depuis la bdd
        self.les_collaborateurs = dao.get_all_collaborateurs() 
        
        if self.les_collaborateurs:
            for collab in self.les_collaborateurs:
                affichage = f"{collab.nom.upper()} {collab.prenom} ({collab.email})"
                self.listbox_collabs.insert(tk.END, affichage)

    def ajouter_collab(self):
        fenetre = PopupCollaborateur(self) 
        self.wait_window(fenetre)
        self.rafraichir_liste() 

    def modifier_collab(self):
        selection = self.listbox_collabs.curselection()
        if not selection:
            messagebox.showwarning("Attention", "Sélectionnez un collaborateur à modifier")
            return 
        
        index = selection[0]
        collab_a_modifier = self.les_collaborateurs[index]
        
        # On ouvre le popup en lui passant le collaborateur existant
        fenetre = PopupCollaborateur(self, collab_a_modifier)
        self.wait_window(fenetre)
        self.rafraichir_liste()
        
    def supprimer_collab(self):
        selection = self.listbox_collabs.curselection()
        if not selection:
            messagebox.showwarning("Attention", "Sélectionnez un collab à supprimer")
            return
            
        index = selection[0]
        collab = self.les_collaborateurs[index]
        
        #On demande la confirmation avant de supprimer le collab
        reponse = messagebox.askyesno("Confirmation", f"Supprimer {collab.nom} de l'équipe ?")
        if reponse:
            dao = DAOCollaborateur.get_instance()
            if dao.delete_collaborateur(collab):
                messagebox.showinfo("Succès", "Collaborateur supprimé")
                self.rafraichir_liste()
            else:
                messagebox.showerror("Erreur", "Impossible de supprimer ce collaborateur") 