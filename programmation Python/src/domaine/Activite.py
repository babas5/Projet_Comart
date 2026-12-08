class Activite:
    def __init__(self, code_act, libelle, date_prevue, duree_effective, statut, num_prestation, code_collab, nom_collab="Non assigné"):
        self.code_act = code_act 
        self.libelle = libelle 
        self.date_prevue = date_prevue
        self.duree = duree_effective 
        self.statut = statut 
        self.num_prestation = num_prestation
        self.code_collab = code_collab 
        self.nom_collab = nom_collab