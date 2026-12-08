import sys
import os
#Cette ligne dit à Python de regarder dans le dossier src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import tkinter as tk
from tkinter import ttk
from onglets.OngletClient import OngletClient 
from onglets.OngletContrat import OngletContrat
from onglets.OngletFacture import OngletFacture
from onglets.OngletAdmin import OngletAdmin
from vues.FenetreConnexion import FenetreConnexion # type: ignore

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__() 

        self.title("Gestion d'activité société Com'Art") 
        self.geometry("900x700")

        self.notebook = ttk.Notebook(self) 
        self.notebook.pack(expand=True, fill="both")

        self.onglet_clients = OngletClient(self.notebook) 
        self.onglet_contrats = OngletContrat(self.notebook) 
        self.onglet_factures = OngletFacture(self.notebook)
        self.onglet_admin = OngletAdmin(self.notebook)

        self.notebook.add(self.onglet_clients, text="Clients et Devis") 
        self.notebook.add(self.onglet_contrats, text="Contrats, Prestations et Activités") 
        self.notebook.add(self.onglet_factures, text="Facturation et Paiements") 
        self.notebook.add(self.onglet_admin, text="Gestion Collaborateurs") 

        # on ouvre la petite fenetre de connexion par dessus la grande
        fenetre_connexion = FenetreConnexion(self)

if __name__ == "__main__":
    app = MainWindow() 
    app.mainloop()  