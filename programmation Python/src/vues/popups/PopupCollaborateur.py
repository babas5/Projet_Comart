import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from domaine.Collaborateur import Collaborateur
from DAO.DAOCollaborateur import DAOCollaborateur

class PopupCollaborateur(tk.Toplevel):
    def __init__(self, parent, collab_a_modifier=None):
        super().__init__(parent)
        
        # On garde une trace si c'est une modif ou un ajout
        self.collab_existant = collab_a_modifier
        
        if self.collab_existant:
            self.title("Modifier Collaborateur")
        else:
            self.title("Nouveau Collaborateur")
            
        self.geometry("400x550")
        self.grab_set() # Bloque la fenêtre principale

        tk.Label(self, text="Nom :").pack(pady=(15, 5))
        self.entry_nom = tk.Entry(self)
        self.entry_nom.pack()

        tk.Label(self, text="Prénom :").pack(pady=5)
        self.entry_prenom = tk.Entry(self)
        self.entry_prenom.pack()
 
        tk.Label(self, text="Email :").pack(pady=5)
        self.entry_email = tk.Entry(self)
        self.entry_email.pack()

        tk.Label(self, text="Mot de passe :").pack(pady=5)
        # On utilise show="*" pour cacher le mot de passe
        self.entry_mdp = tk.Entry(self, show="*")
        self.entry_mdp.pack()

        # On remplit dxirect les champs si c'est une modification
        if self.collab_existant:
            self.entry_nom.insert(0, self.collab_existant.nom)
            self.entry_prenom.insert(0, self.collab_existant.prenom)
            self.entry_email.insert(0, self.collab_existant.email)
            self.entry_mdp.insert(0, self.collab_existant.mdp)
            
            texte_bouton = "Enregistrer les modifications"
        else:
            texte_bouton = "Créer le compte"
            
        # Bouton de validation
        ttk.Button(self, text= texte_bouton, command=self.valider ).pack(pady=30)

    def valider(self):
        # Récupération des données
        nom = self.entry_nom.get()
        prenom = self.entry_prenom.get()
        email = self.entry_email.get()
        mdp = self.entry_mdp.get()

        # Vérification champs non vides
        if nom == "" or email == "" or mdp == "":
            messagebox.showerror("Erreur", "Le nom, l'email et le mot de passe sont obligatoires")
            return

        dao = DAOCollaborateur.get_instance()

        if self.collab_existant:
            #  Cas de modif du collab
            self.collab_existant.nom = nom
            self.collab_existant.prenom = prenom
            self.collab_existant.email = email
            self.collab_existant.mdp = mdp
            
            succes = dao.update_collaborateur(self.collab_existant)
            if succes:
                messagebox.showinfo("Succès", "Collaborateur mis à jour !")
                self.destroy()
            else:
                messagebox.showerror("Erreur", "Échec de la mise à jour.")
        else:
            # Création de collab
            nouveau = Collaborateur(
                id_collaborateur=None,
                nom=nom,
                prenom=prenom,
                email=email,
                mdp=mdp
            )
            
            id_genere = dao.insert_collaborateur(nouveau)
            if id_genere != -1:
                messagebox.showinfo("Succès", f"Collaborateur {prenom} ajouté avec succès !")
                self.destroy()
            else:
                messagebox.showerror("Erreur", "Impossible de créer le compte.")