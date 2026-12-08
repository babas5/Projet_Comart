import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from domaine.Contrat import Contrat
from DAO.DAODevis import DAODevis 
from DAO.DAOContrat import DAOContrat

class PopupContrat(tk.Toplevel):
    def  __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        
        self.title("Nouveau Contrat")
        self.geometry("300x500")

        self.transient(parent) # Pour que la popup reste lié a la fenntre principal et quelle ce mette au dessus 
        self.grab_set() #pour empecher l'utilisateur de clicker ailleur

        # Récupération des devis qui n'ont pas encore de contrat
        dao_devis = DAODevis.get_instance()
        self.liste_vrais_devis = [d for d in dao_devis.get_all_devis() if d.id_contrat is None]

        tk.Label(self, text="Devis :").pack(pady=5)
        self.combo_devis = ttk.Combobox(self, state="readonly", width=35)
        self.combo_devis["values"] = [f"Devis #{d.id_devis} - {d.description} ({d.prix_total} euros)" for d in self.liste_vrais_devis]
        self.combo_devis.pack()
        # quand on choisit un devis on pre-remplit le montant
        self.combo_devis.bind("<<ComboboxSelected>>", self.remplir_montant)

        tk.Label(self, text="Date de debut (AAAA-MM-JJ) :").pack(pady=5)
        self.entree_date = tk.Entry(self)
        self.entree_date.pack()

        tk.Label(self, text="Duree (en mois) :").pack(pady=5)
        self.entree_duree = tk.Entry(self)
        self.entree_duree.pack()

        tk.Label(self, text="Nombre de publications :").pack(pady=5)
        self.entree_publications = tk.Entry(self)
        self.entree_publications.insert(0, "0")
        self.entree_publications.pack()

        tk.Label(self, text="Periodicite :").pack(pady=5)
        self.combo_periodicite = ttk.Combobox(self, state="readonly", values=["", "hebdomadaire", "mensuelle", "annuelle"])
        self.combo_periodicite.pack()

        tk.Label(self, text="Montant global :").pack(pady=5)
        self.entree_montant = tk.Entry(self)
        self.entree_montant.pack()

        tk.Label(self, text="Conditions de paiement :").pack(pady=5)
        self.entree_conditions = tk.Entry(self, width=35)
        self.entree_conditions.pack()

        tk.Button(self, text="Enregistrer", command=self.valider, bg="lightgreen").pack(pady=20)

        if not self.liste_vrais_devis:
            messagebox.showinfo("Info", "Aucun devis sans contrat pour l'instant", parent=self)

    def remplir_montant(self, event):
        devis_choisi = self.liste_vrais_devis[self.combo_devis.current()]
        self.entree_montant.delete(0, tk.END)
        self.entree_montant.insert(0, str(devis_choisi.prix_total))

    def valider(self):
        index = self.combo_devis.current()
        date_d = self.entree_date.get()
        duree = self.entree_duree.get()
        nb_pub = self.entree_publications.get()
        periodicite = self.combo_periodicite.get()
        montant = self.entree_montant.get()
        conditions = self.entree_conditions.get()

        # verification de base
        if index == -1 or not date_d or not duree or not montant or not conditions:
            messagebox.showerror("Erreur", "Remplis tous les champs obligatoires", parent=self)
            return

        try:
            duree = int(duree)
            nb_pub = int(nb_pub)
            montant = float(montant)
        except ValueError:
            messagebox.showerror("Erreur", "Duree, publications et montant doivent etre des nombres", parent=self)
            return

        devis_choisi = self.liste_vrais_devis[index]

        nouveau_contrat = Contrat(
            num_contrat=None,
            date_debut=date_d,
            duree=duree,
            nb_publications=nb_pub,
            periodicite=periodicite if periodicite else None, # la periodicite peut etre vide dans la bdd
            montant=montant,
            conditions_paiement=conditions,
            num_devis=devis_choisi.id_devis
        )

        # on envoie dans mysql puis on rattache le devis au contrat
        dao = DAOContrat.get_instance()
        id_nouveau = dao.insert_contrat(nouveau_contrat)

        if id_nouveau != -1:
            DAODevis.get_instance().lier_contrat(devis_choisi.id_devis, id_nouveau)
            messagebox.showinfo("Succes", "Le contrat a bien ete cree !", parent=self)
            self.destroy()
        else:
            messagebox.showerror("Erreur", "Ca a plante dans la base de donnees", parent=self)
