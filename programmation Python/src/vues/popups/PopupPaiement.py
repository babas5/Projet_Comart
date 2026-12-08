import tkinter as tk
from tkinter import ttk, messagebox
from domaine.Paiement import Paiement # type: ignore
from DAO.DAOPaiement import DAOPaiement # type: ignore
from DAO.DAOFacture import DAOFacture # type: ignore

class PopupPaiement(tk.Toplevel):
    def __init__(self, parent, facture_concernee):
        super().__init__(parent)
        self.parent = parent
        self.facture = facture_concernee
        
        self.title("Enregistrer un paiement")
        self.geometry("300x300")
        self.transient(parent) 
        self.grab_set() 

        tk.Label(self, text=f"Paiement pour la facture {self.facture.num}", font=("Arial", 10, "bold")).pack(pady=(15, 5))
        tk.Label(self, text=f"Montant total attendu : {self.facture.montant_total} €", fg="blue").pack(pady=5)

        tk.Label(self, text="Date du paiement (AAAA-MM-JJ) :").pack(pady=5)
        self.entree_date = tk.Entry(self)
        self.entree_date.pack()

        tk.Label(self, text="Montant payé (€) :").pack(pady=5)
        self.entree_montant = tk.Entry(self)
        self.entree_montant.pack()

        ttk.Button(self, text="Valider le paiement", command=self.valider).pack(pady=20)

    def valider(self):
        try:
            montant_saisi = float(self.entree_montant.get())
            
            # Créer le paiement en base
            # Créer le paiement en base
            nouveau_paiement = Paiement(
                id_paiement=None,
                date_paiement=self.entree_date.get(),
                montant=montant_saisi,
                id_facture=self.facture.id_facture
            )
            
            dao_paiement = DAOPaiement.get_instance()
            dao_paiement.insert_paiement(nouveau_paiement)

            # Recalculer le total payé pour cette facture
            tous_les_paiements = dao_paiement.select_by_facture(self.facture.id_facture)
            total_deja_paye = sum(p.montant for p in tous_les_paiements)

            # Utiliser ta fonction pour changer l'état 
            self.facture.actualiser_etat(total_deja_paye)

            # Sauvegarder le nouvel état de la facture dans la BDD
            dao_facture = DAOFacture.get_instance()
            dao_facture.update_facture(self.facture)

            messagebox.showinfo("Succès", f"Paiement enregistré ! Nouveau statut : {self.facture.etat}")
            self.destroy()
            
        except ValueError:
            messagebox.showerror("Erreur", "Veuillez entrer un montant valide avec des chiffres.")
        except Exception as e:
            messagebox.showerror("Erreur", f"Une erreur s'est produite : {e}")