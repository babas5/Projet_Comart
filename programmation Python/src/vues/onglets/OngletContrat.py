import tkinter as tk
from tkinter import ttk
from DAO.DAOPrestation import DAOPrestation
from DAO.DAOActivite import DAOActivite 
from popups.PopupPrestation import PopupPrestation
from popups.PopupActivite import PopupActivite  
from popups.PopupContrat import PopupContrat
from tkinter import messagebox # pour afficher un message d erreur
from Export_csv import Export_csv


# on importe le DAO pour lire la base de donnees
from DAO.DAOContrat import DAOContrat

class OngletContrat(ttk.Frame):
    def __init__(self, container):
        super().__init__(container)
        
        self.les_vrais_contrats = []
        
        # ZONE GAUCHE : LES CONTRATS
        self.frame_contrats = ttk.LabelFrame(self, text="Liste des Contrats")
        self.frame_contrats.pack(side="left", fill="both", expand=True, padx=5, pady=10)

        # AJOUT DE EXPORTSELECTION ICI
        self.listbox_contrats = tk.Listbox(self.frame_contrats, exportselection=False)
        self.listbox_contrats.pack(fill="both", expand=True, padx=5, pady=5)
        self.listbox_contrats.bind('<<ListboxSelect>>', self.afficher_les_prestations)

        # ZONE MILIEU : LES PRESTATIONS
        self.les_vraies_prestations = []

        self.frame_milieu = ttk.Frame(self)
        self.frame_milieu.pack(side="left", fill="both", expand=True, padx=5, pady=10)

        # La boite du haut : Prestations
        self.frame_prestations = ttk.LabelFrame(self.frame_milieu, text="Prestations du contrat")
        self.frame_prestations.pack(fill="both", expand=True, pady=(0, 5))

        # AJOUT DE EXPORTSELECTION ICI
        self.listbox_prestations = tk.Listbox(self.frame_prestations, exportselection=False)
        self.listbox_prestations.pack(fill="both", expand=True, padx=5, pady=5)
        self.listbox_prestations.bind('<<ListboxSelect>>', self.afficher_les_activites)

        # La boite du bas : Activites
        self.frame_activites = ttk.LabelFrame(self.frame_milieu, text="Activites de la prestation")
        self.frame_activites.pack(fill="both", expand=True, pady=(5, 0))

        self.frame_assign = ttk.Frame(self.frame_activites)
        self.frame_assign.pack(fill="x", padx=5, pady=5)

        tk.Label(self.frame_assign, text="Assigner à :").pack(side="left")

        self.combo_collab = ttk.Combobox(self.frame_assign, state="readonly")
        self.combo_collab.pack(side="left", fill="x", expand=True, padx=5)

        ttk.Button(self.frame_assign, text="OK", width=5, command=self.valider_assignation).pack(side="left")

        # AJOUT DE EXPORTSELECTION ICI
        self.listbox_activites = tk.Listbox(self.frame_activites, exportselection=False)
        self.listbox_activites.pack(fill="both", expand=True, padx=5, pady=5)

        # ZONE DROITE : BOUTONS
        self.frame_actions = ttk.Frame(self)
        self.frame_actions.pack(side="right", fill="y", padx=10, pady=10)

        ttk.Button(self.frame_actions, text="Nouveau contrat", command=self.popup_contrat).pack(fill="x", pady=10)
        ttk.Button(self.frame_actions, text="Ajouter une prestation", command=self.popup_prestation).pack(fill="x", pady=10)
        ttk.Button(self.frame_actions, text="Rafraichir", command=self.rafraichir_liste).pack(fill="x", pady=10)
        ttk.Button(self.frame_actions, text="Ajouter une activite", command=self.popup_activite).pack(fill="x", pady=10)
        ttk.Button(self.frame_actions, text="Exporter prestations (csv)", command=self.exporter_prestations_csv).pack(fill="x", pady=30)

        # on rempli la liste direct a louverture
        self.rafraichir_liste()
        self.charger_equipe()

    def rafraichir_liste(self):
        # On nettoie l'ecran
        self.listbox_contrats.delete(0, tk.END)
        self.listbox_prestations.delete(0, tk.END)
        self.listbox_activites.delete(0, tk.END)
        
        # on vide nos sauvegardes pour eviter les bugs de clic
        self.les_vraies_prestations = []
        
        # On va chercher les contrats dans la bdd
        dao = DAOContrat.get_instance()
        self.les_vrais_contrats = dao.get_all_contrats()
        
        # On reaffiche la liste de gauche
        if not self.les_vrais_contrats:
            self.listbox_contrats.insert(tk.END, "Aucun contrat dans la base pour linstant")
        else:
            for contrat in self.les_vrais_contrats:
                affichage = f"Contrat #{contrat.num_contrat} - Debut: {contrat.date_debut} - {contrat.montant} euros"
                self.listbox_contrats.insert(tk.END, affichage)
                
        print("Rafraichissement de l'onglet termine !")

    def afficher_les_prestations(self, event):
        self.listbox_prestations.delete(0, tk.END)
        self.listbox_activites.delete(0, tk.END) # on vide aussi les activites par securite
        
        selection = self.listbox_contrats.curselection()
        if not selection:
            return 
            
        index = selection[0]
        contrat_choisi = self.les_vrais_contrats[index]
        
        dao_prest = DAOPrestation.get_instance()
        ses_prestations = dao_prest.select_by_contrat(contrat_choisi.num_contrat)
        
        # On sauvegarde la liste ici 
        self.les_vraies_prestations = ses_prestations
        
        if not ses_prestations:
            self.listbox_prestations.insert(tk.END, "Aucune prestation pour ce contrat.")
        else:
            for prest in ses_prestations:
                affichage = f"[{prest.type}] a {prest.lieu} le {prest.date_prevue} - Photos: {prest.nb_photos}"
                self.listbox_prestations.insert(tk.END, affichage)

    def popup_contrat(self):
        # on ouvre le popup puis on recharge la liste quand il se ferme
        fenetre = PopupContrat(self)
        self.wait_window(fenetre)
        self.rafraichir_liste()

    def popup_prestation(self):
        # on verifie qu il a bien clique sur un contrat a gauche d abord
        selection = self.listbox_contrats.curselection()
        if not selection:
            messagebox.showwarning("Attention", "Selectionne un contrat dabord !")
            return
            
        index = selection[0]
        contrat_choisi = self.les_vrais_contrats[index]
        
        # on ouvre le popup en lui donnant le numero du contrat
        fenetre = PopupPrestation(self, contrat_choisi.num_contrat)
        self.wait_window(fenetre)
        
        # quand le popup se ferme on met a jour la liste de droite direct
        self.afficher_les_prestations(None)
    
    def afficher_les_activites(self, event):
        self.listbox_activites.delete(0, tk.END)
        selection = self.listbox_prestations.curselection()
        if not selection:
            return
            
        index = selection[0]
        prestation_choisie = self.les_vraies_prestations[index]
        
        dao_act = DAOActivite.get_instance()
        # On récupère les objets 
        self.les_vraies_activites = dao_act.select_by_prestation(prestation_choisie.num_prestation)
        
        if not self.les_vraies_activites:
            self.listbox_activites.insert(tk.END, "Aucune activité pour cette prestation.")
        else:
            for act in self.les_vraies_activites:
                affichage = f"[{act.statut}] {act.libelle} - Resp: {act.nom_collab}"
                self.listbox_activites.insert(tk.END, affichage)


    def popup_activite(self):
        # on verifie qu'il a bien selectionne une prestation au milieu
        selection = self.listbox_prestations.curselection()
        if not selection:
            messagebox.showwarning("Attention", "Selectionne une prestation dabord !")
            return
            
        index = selection[0] 
        prestation_choisie = self.les_vraies_prestations[index]
        
        # on ouvre le popup
        fenetre = PopupActivite(self, prestation_choisie.num_prestation)
        self.wait_window(fenetre)
        
        # on rafraichit la liste des activites en bas
        self.afficher_les_activites(None)

    def valider_assignation(self):
        #  On récupère ce qui est sélectionné
        selection_act = self.listbox_activites.curselection()
        index_collab = self.combo_collab.current()

        if not selection_act:
            messagebox.showwarning("Attention", "Sélectionne d'abord une activité dans la liste !")
            return
        if index_collab == -1:
            messagebox.showwarning("Attention", "Sélectionne un collaborateur dans la liste déroulante !")
            return

        # On récupère les objets correspondants
        activite_choisie = self.les_vraies_activites[selection_act[0]]
        collaborateur_choisi = self.equipe[index_collab]

        # On demande au DAO de faire la mise à jour dansn la base
        dao_act = DAOActivite.get_instance()
        succes = dao_act.update_assignation(activite_choisie.code_act, collaborateur_choisi.id_collaborateur)

        if succes:
            messagebox.showinfo("Succès", f"L'activité a bien été assignée à {collaborateur_choisi.prenom} !")
            # On rafraîchit l'affichage pour que le nom apparaisse dans la liste
            self.afficher_les_activites(None)
        else:
            messagebox.showerror("Erreur", "Impossible de mettre à jour l'assignation en base de données.")

    
    def charger_equipe(self):
        try:
            from DAO.DAOCollaborateur import DAOCollaborateur
            dao = DAOCollaborateur.get_instance()
            self.equipe = dao.get_all_collaborateurs()
            
            if self.equipe:
                # On remplit la combobox avec "Nom Prenom"
                noms = [f"{c.nom} {c.prenom}" for c in self.equipe]
                self.combo_collab['values'] = noms
                print(f"Équipe chargée : {len(noms)} collaborateurs trouvés.")
            else:
                print("Attention : Aucun collaborateur trouvé dans la base.")
        except Exception as e:
            print(f"Erreur lors du chargement de l'équipe : {e}")




    def exporter_prestations_csv(self):
        selection = self.listbox_contrats.curselection()
        if (not selection):
            messagebox.showwarning("Attention", "Sélectionne un contrat avant d'exporter ses prestations !")
            return            
        index = selection[0]
        contrat_choisi = self.les_vrais_contrats[index]
        
        Export_csv.exporter_prestations(contrat_choisi.num_contrat)