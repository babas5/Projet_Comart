import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from domaine.Client import Client
from DAO.DAOClient import DAOClient # type: ignore

class PopupClient(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Nouveau Client")
        self.geometry("400x600")

        # On met directement les éléments de haut en bas
        tk.Label(self, text="Type de client :").pack(pady=5)
        self.combo_type = ttk.Combobox(self, values=["particulier", "entreprise"], state="readonly")
        self.combo_type.set("particulier")
        self.combo_type.pack()

        tk.Label(self, text="Nom :").pack(pady=5)
        self.entry_nom = tk.Entry(self)
        self.entry_nom.pack()

        tk.Label(self, text="Prénom :").pack(pady=5)
        self.entry_prenom = tk.Entry(self)
        self.entry_prenom.pack()

        tk.Label(self, text="Raison Sociale (si entreprise) :").pack(pady=5)
        self.entry_raison = tk.Entry(self)
        self.entry_raison.pack()

        tk.Label(self, text="Adresse postale :").pack(pady=5)
        self.entry_adresse = tk.Entry(self)
        self.entry_adresse.pack()

        tk.Label(self, text="Téléphone :").pack(pady=5)
        self.entry_tel = tk.Entry(self)
        self.entry_tel.pack()

        tk.Label(self, text="Email :").pack(pady=5)
        self.entry_email = tk.Entry(self)
        self.entry_email.pack()

        tk.Label(self, text="Statut :").pack(pady=5)
        self.combo_statut = ttk.Combobox(self, values=["prospect", "client", "ancien"], state="readonly")
        self.combo_statut.set("prospect")
        self.combo_statut.pack()

        tk.Button(self, text="Enregistrer le client", command=self.valider_formulaire, bg="lightgreen").pack(pady=20)

    def valider_formulaire(self):
        type_client = self.combo_type.get()
        nom = self.entry_nom.get()
        prenom = self.entry_prenom.get()
        raison = self.entry_raison.get()
        adresse = self.entry_adresse.get()
        tel = self.entry_tel.get()
        email = self.entry_email.get()
        statut = self.combo_statut.get()

        if nom == "" and raison == "":
            messagebox.showerror("Erreur", "Veuillez renseigner un nom ou une raison sociale !")
            return

        nouveau_client = Client(
            nom=nom, prenom=prenom, raison_sociale=raison, 
            adresse=adresse, tel=tel, email=email, 
            statut=statut, type_client=type_client
        )

        dao = DAOClient.get_instance()
        id_genere = dao.insert_client(nouveau_client)

        if id_genere != -1:
            messagebox.showinfo("Succès", "Le client a été enregistré dans la base de données !")
            self.destroy() 
        else:
            messagebox.showerror("Erreur", "Problème lors de l'enregistrement dans la base.")