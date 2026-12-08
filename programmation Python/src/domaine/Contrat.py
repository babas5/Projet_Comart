class Contrat:
    def __init__(self, num_contrat, date_debut, duree, nb_publications, periodicite, montant, conditions_paiement, num_devis):
        self.num_contrat = num_contrat
        self.date_debut = date_debut
        self.duree = duree
        self.nb_publications = nb_publications 
        self.periodicite = periodicite         
        self.montant = montant
        self.conditions_paiement = conditions_paiement 
        self.num_devis = num_devis