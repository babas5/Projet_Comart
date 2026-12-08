class Devis:
    def __init__(self, description, quantites_prevues_photos, quantites_prevues_videos, details_couts, prix_total, date_emission, date_validite, statut, id_client, id_collaborateur, id_contrat, id_devis=None):
        self.id_devis = id_devis
        self.description = description
        self.quantites_prevues_photos = quantites_prevues_photos
        self.quantites_prevues_videos = quantites_prevues_videos
        self.details_couts = details_couts
        self.prix_total = prix_total
        self.date_emission = date_emission
        self.date_validite = date_validite
        self.statut = statut
        self.id_client = id_client
        self.id_collaborateur = id_collaborateur
        self.id_contrat = id_contrat