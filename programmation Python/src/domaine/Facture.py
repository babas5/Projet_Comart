class Facture:
    def __init__(self, num, date_emission, montant_total, etat, id_contrat, id_facture=None):
        self.id_facture = id_facture
        self.num = num
        self.date_emission = date_emission
        self.montant_total = montant_total
        self.etat = etat
        self.id_contrat = id_contrat

    # Cette méthode éviter de faire des calculs compliqués dans l'interface 
    def actualiser_etat(self, total_deja_paye):
        if total_deja_paye == 0:
            self.etat = "en attente"
        elif total_deja_paye < self.montant_total:
            self.etat = "partiellement payée"
        else:
            self.etat = "payée"