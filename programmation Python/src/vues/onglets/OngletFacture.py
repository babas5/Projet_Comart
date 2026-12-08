import tkinter as tk
from tkinter import ttk
from DAO.DAOFacture import DAOFacture # Ajout de l'import
from tkinter import messagebox
from Export_csv import Export_csv
from popups.PopupFacture import PopupFacture
from popups.PopupPaiement import PopupPaiement


class OngletFacture(ttk.Frame):
    def __init__(self, container):
        super().__init__(container)

        self.historique = ttk.LabelFrame(self, text="Historique des Factures")
        self.historique.pack(fill="both", expand=True, padx=10, pady=10)

        # Ajout d'une variable pour stocker les objets factures
        self.les_vraies_factures = []

        self.tableau_factures = ttk.Treeview(self.historique, columns=("numero", "date", "montant", "statut"), show='headings')
        
        self.tableau_factures.heading("numero", text="Numéro de Facture")
        self.tableau_factures.heading("date", text="Date d'émission")
        self.tableau_factures.heading("montant", text="Montant Total")
        self.tableau_factures.heading("statut", text="Statut de Paiement")

        self.tableau_factures.pack(fill="both", expand=True, padx=10, pady=10) 

        self.cadre_actions = ttk.Frame(self)
        self.cadre_actions.pack(fill="x", padx=10, pady=10)

        # Bouton pour générer une facture
        self.bouton_facture = ttk.Button(self.cadre_actions, text="Générer une facture", command=self.ouvrir_formulaire_facture)
        self.bouton_facture.pack(side="left", padx=10)

        # Bouton pour enregistrer un paiement
        self.bouton_paiement = ttk.Button(self.cadre_actions, text="Enregistrer un paiement", command=self.ouvrir_formulaire_paiement)
        self.bouton_paiement.pack(side="left", padx=10)

        # Bouton pour l'exportation CSV
        self.bouton_export = ttk.Button(self.cadre_actions, text="Exporter la facture (csv)", command=self.exporter_factures_csv)
        self.bouton_export.pack(side="right", padx=10)
        
        # On rajoute un bouton Rafraichir comme sur les autres onglets
        self.bouton_rafraichir = ttk.Button(self.cadre_actions, text="Rafraîchir", command=self.rafraichir_liste)
        self.bouton_rafraichir.pack(side="right", padx=10)

        # On remplit le tableau au lancement
        self.rafraichir_liste()

    def rafraichir_liste(self):
        # 1. On vide le tableau (Treeview a une façon spéciale de se vider)
        for ligne in self.tableau_factures.get_children():
            self.tableau_factures.delete(ligne)
            
        # 2. On va chercher les données
        dao = DAOFacture.get_instance()
        self.les_vraies_factures = dao.get_all_factures()
        
        # 3. On remplit le tableau ligne par ligne
        for f in self.les_vraies_factures:
            # On insère les valeurs dans le même ordre que les colonnes ("numero", "date", "montant", "statut")
            self.tableau_factures.insert("", "end", values=(f.num, f.date_emission, f"{f.montant_total} €", f.etat))

    def ouvrir_formulaire_facture(self):
        # Ouvre la petite fenêtre pour créer la facture
        fenetre = PopupFacture(self)
        self.wait_window(fenetre)
        # Met à jour le tableau une fois la fenêtre fermée
        self.rafraichir_liste()

    def ouvrir_formulaire_paiement(self):
        # Vérifie qu'une ligne est bien sélectionnée dans le tableau
        selection = self.tableau_factures.selection()
        if not selection:
            messagebox.showwarning("Attention", "Sélectionnez d'abord une facture dans le tableau pour la payer !")
            return

        # Récupère la facture sélectionnée
        item_clique = selection[0]
        index_ligne = self.tableau_factures.index(item_clique)
        facture_choisie = self.les_vraies_factures[index_ligne]

        # Bloque le paiement si elle est déjà payée
        if facture_choisie.etat == "payée":
            messagebox.showinfo("Info", "Cette facture est déjà totalement payée !")
            return

        # Ouvre la fenêtre de paiement en lui envoyant la bonne facture
        fenetre = PopupPaiement(self, facture_choisie)
        self.wait_window(fenetre)
        # Met à jour le tableau
        self.rafraichir_liste() 


    def exporter_factures_csv(self):
        selection = self.tableau_factures.selection()
        
        if (not selection):
            messagebox.showwarning("Attention", "Sélectionne une facture avant de l'exporter !")
            return

        item_clique = selection[0]
        index_ligne = self.tableau_factures.index(item_clique)
        
        facture_choisie = self.les_vraies_factures[index_ligne]
        
        Export_csv.exporter_factures(facture_choisie.id_contrat)
