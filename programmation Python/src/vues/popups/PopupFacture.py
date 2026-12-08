import tkinter as tk
from tkinter import ttk, messagebox
from domaine.Facture import Facture # type: ignore
from DAO.DAOFacture import DAOFacture # type: ignore
from DAO.DAOContrat import DAOContrat # type: ignore

class PopupFacture(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        
        self.title("Générer une Facture")
        self.geometry("350x400")
        self.transient(parent) 
        self.grab_set() 

        # Récupérer les contrats pour les associer à la facture
        dao_contrat = DAOContrat.get_instance()
        self.liste_contrats = dao_contrat.get_all_contrats()

        tk.Label(self, text="Choisir le Contrat :", font=("Arial", 10, "bold")).pack(pady=(15, 5))
        
        if not self.liste_contrats:
            tk.Label(self, text="Aucun contrat dans la base.", fg="red").pack()
            self.combo_contrat = None
        else:
            affichage = [f"Contrat #{c.num_contrat} - {c.montant} €" for c in self.liste_contrats]
            self.combo_contrat = ttk.Combobox(self, values=affichage, state="readonly", width=30)
            self.combo_contrat.pack(pady=5)
            self.combo_contrat.current(0)

        tk.Label(self, text="Numéro de Facture (ex: FAC-2026-004) :").pack(pady=5)
        self.entree_num = tk.Entry(self)
        self.entree_num.pack()

        tk.Label(self, text="Date d'émission (AAAA-MM-JJ) :").pack(pady=5)
        self.entree_date = tk.Entry(self)
        self.entree_date.pack()

        tk.Label(self, text="Montant total (€) :").pack(pady=5)
        self.entree_montant = tk.Entry(self)
        self.entree_montant.pack()

        ttk.Button(self, text="Créer la facture", command=self.valider).pack(pady=20)

    def valider(self):
        if not self.combo_contrat or self.combo_contrat.current() == -1:
            messagebox.showerror("Erreur", "Veuillez sélectionner un contrat.")
            return

        contrat_choisi = self.liste_contrats[self.combo_contrat.current()]
        
        # On crée la facture (état par défaut: en attente)
        nouvelle_facture = Facture(
            id_facture=None,
            num=self.entree_num.get(),
            date_emission=self.entree_date.get(),
            montant_total=float(self.entree_montant.get()),
            etat="en attente",
            id_contrat=contrat_choisi.num_contrat
        )

        dao = DAOFacture.get_instance()
        succes = dao.insert_facture(nouvelle_facture)

        if succes:
            messagebox.showinfo("Succès", "Facture générée avec succès !")
            self.destroy()
        else:
            messagebox.showerror("Erreur", "Impossible d'enregistrer la facture.")