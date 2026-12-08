class Paiement:
    def __init__(self, date_paiement, montant, id_facture, id_paiement=None):
        self.id_paiement = id_paiement
        self.date_paiement = date_paiement
        self.montant = montant
        self.id_facture = id_facture