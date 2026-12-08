import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from datetime import date, timedelta
from domaine.SessionEmploye import SessionEmploye 

from domaine.Devis import Devis 
from DAO.DAODevis import DAODevis 
from DAO.DAOClient import DAOClient 

class PopupDevis(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Nouveau Devis")
        self.geometry("450x650")

        # --- 1. RÉCUPÉRATION DES CLIENTS POUR LE MENU DÉROULANT ---
        dao_client = DAOClient.get_instance()
        self.liste_vrais_clients = dao_client.get_all_clients()
        
        # On prépare une liste de texte clair pour l'affichage (ex: "baichou marou - ID: 4")
        noms_clients = []
        for client in self.liste_vrais_clients:
            noms_clients.append(f"{client.nom} {client.prenom}")

        # --- 2. CRÉATION DE L'INTERFACE ---
        tk.Label(self, text="Sélectionner le client :", font=("Arial", 10, "bold")).pack(pady=(15, 5))
        self.combo_client = ttk.Combobox(self, values=noms_clients, state="readonly", width=40)
        self.combo_client.pack()

        tk.Label(self, text="Description du projet :").pack(pady=(15, 5))
        self.entry_desc = tk.Entry(self, width=45)
        self.entry_desc.pack()

        tk.Label(self, text="Nombre de photos prévues :").pack(pady=5)
        self.entry_photos = tk.Entry(self)
        self.entry_photos.pack()

        tk.Label(self, text="Nombre de vidéos prévues :").pack(pady=5)
        self.entry_videos = tk.Entry(self)
        self.entry_videos.pack()

        tk.Label(self, text="Détail des coûts (ex: Frais de route) :").pack(pady=5)
        self.entry_couts = tk.Entry(self, width=45)
        self.entry_couts.pack()

        tk.Label(self, text="Prix Total (€) :", font=("Arial", 10, "bold")).pack(pady=5)
        self.entry_prix = tk.Entry(self)
        self.entry_prix.pack()

        # Bouton Enregistrer
        tk.Button(self, text="Enregistrer le Devis", command=self.valider_devis, bg="lightblue", font=("Arial", 12, "bold")).pack(pady=30)

    def valider_devis(self):
        # 1. Vérifier qu'un client a bien été sélectionné
        index_choisi = self.combo_client.current()
        if index_choisi == -1:
            messagebox.showerror("Erreur", "Veuillez d'abord sélectionner un client !")
            return

        # 2. Récupérer l'ID du client choisi
        client_selectionne = self.liste_vrais_clients[index_choisi]
        id_du_client = client_selectionne.id_client

        # 3. Récupérer les champs (avec des sécurités si c'est vide)
        description = self.entry_desc.get()
        couts = self.entry_couts.get()
        
        # On sécurise la conversion en chiffres
        try:
            nb_photos = int(self.entry_photos.get() or 0)
            nb_videos = int(self.entry_videos.get() or 0)
            prix_total = float(self.entry_prix.get() or 0.0)
        except ValueError:
            messagebox.showerror("Erreur", "Le prix et les quantités doivent être des nombres !")
            return

        # 4. Dates automatiques : Aujourd'hui et Validité dans 30 jours
        date_jour = date.today().strftime("%Y-%m-%d")
        date_fin = (date.today() + timedelta(days=30)).strftime("%Y-%m-%d")

        # 5. Création de l'objet Devis
        nouveau_devis = Devis(
            id_devis=None,
            description=description,
            quantites_prevues_photos=nb_photos,
            quantites_prevues_videos=nb_videos,
            details_couts=couts,
            prix_total=prix_total,
            date_emission=date_jour,
            date_validite=date_fin,
            statut="en attente",
            id_client=id_du_client,
            id_collaborateur=SessionEmploye.id_connecte, # on prend le vrai id du gars connecte
            id_contrat=None       # Pas encore signé
        )

        # 6. Envoi à la base de données
        dao = DAODevis.get_instance()
        id_genere = dao.insert_devis(nouveau_devis)

        if id_genere != -1:
            messagebox.showinfo("Succès", f"Le devis a été enregistré avec succès pour {client_selectionne.nom} !")
            self.destroy()
        else:
            messagebox.showerror("Erreur", "Impossible d'enregistrer le devis dans la base.")