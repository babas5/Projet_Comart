import tkinter as tk
from tkinter import ttk
from popups.PopupClient import PopupClient
from popups.PopupDevis import PopupDevis
from domaine.Client import Client 
from DAO.DAOClient import DAOClient # type: ignore
from DAO.DAODevis import DAODevis # type: ignore

class OngletClient(ttk.Frame):
    def __init__(self, container):
        super().__init__(container)
        
        # on sauvegarde la liste de clients ici pour retrouver les ID quand on clique
        self.les_vrais_clients = []
        
        # ZONE GAUCHE : LES CLIENTS
        self.frame_clients = ttk.LabelFrame(self, text="Liste des Clients")
        self.frame_clients.pack(side="left", fill="both", expand=True, padx=5, pady=10)

        self.listbox_clients = tk.Listbox(self.frame_clients)
        self.listbox_clients.pack(fill="both", expand=True, padx=5, pady=5)
        
        # on ecoute les clics de la souris sur la liste des clients
        self.listbox_clients.bind('<<ListboxSelect>>', self.afficher_les_devis)

        # ZONE MILIEU : LES DEVIS
        self.frame_devis = ttk.LabelFrame(self, text="Devis du client sélectionné")
        self.frame_devis.pack(side="left", fill="both", expand=True, padx=5, pady=10)

        self.listbox_devis = tk.Listbox(self.frame_devis)
        self.listbox_devis.pack(fill="both", expand=True, padx=5, pady=5)

        # ZONE DROITE : BOUTONS 
        self.frame_actions = ttk.Frame(self)
        self.frame_actions.pack(side="right", fill="y", padx=10, pady=10)

        ttk.Button(self.frame_actions, text="Nouveau Client",  command=self.AjouterClient).pack(fill="x", pady=10)
        ttk.Button(self.frame_actions, text="Nouveau Devis", command=self.ouverture_formulaire_devis).pack(fill="x", pady=10)

        # on charge les clients directs au lancement de lappli
        self.rafraichir_liste()

    def AjouterClient(self):
        fenetre = PopupClient(self)
        fenetre.grab_set()
        self.wait_window(fenetre)
        self.rafraichir_liste() # met a jour direct

    def ouverture_formulaire_devis(self):
        fenetre_devis = PopupDevis(self)
        fenetre_devis.grab_set()
        self.wait_window(fenetre_devis)
        
        #si un client est selectionne, on rafraichit ses devis en fermant le popup
        selection = self.listbox_clients.curselection()
        if selection:
            self.afficher_les_devis(None)

    def rafraichir_liste(self):
        self.listbox_clients.delete(0, tk.END)
        dao = DAOClient.get_instance()
        self.les_vrais_clients = dao.get_all_clients()
        
        if self.les_vrais_clients:
            for client in self.les_vrais_clients:
                affichage = f"{client.nom} {client.prenom} - ({client.statut})"
                self.listbox_clients.insert(tk.END, affichage)

    def afficher_les_devis(self, event):
        # on vide la liste des devis pour mettre les nouveaux
        self.listbox_devis.delete(0, tk.END)
        
        # on regarde sur quelle ligne le gars a clique
        selection = self.listbox_clients.curselection()
        if not selection:
            return # si ya pas de clic on fait rien
            
        index = selection[0]
        client_choisi = self.les_vrais_clients[index]
        
        # on va chercher ses devis dans la BDD
        dao_devis = DAODevis.get_instance()
        ses_devis = dao_devis.get_devis_by_client(client_choisi.id_client)
        
        # on les affiche dans la liste du milieu
        if not ses_devis:
            self.listbox_devis.insert(tk.END, "Aucun devis pour ce client.")
        else:
            for devis in ses_devis:
                affichage = f"Devis {devis.date_emission} | {devis.prix_total} € | {devis.statut}"
                self.listbox_devis.insert(tk.END, affichage)