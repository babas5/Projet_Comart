class Client:
    def __init__(self, nom, prenom, raison_sociale, adresse, tel, email, statut, type_client, id_client=None):        
        self.id_client = id_client
        self.nom = nom
        self.prenom = prenom
        self.raison_sociale = raison_sociale
        self.adresse = adresse
        self.tel = tel
        self.email = email
        self.statut = statut
        self.type_client = type_client

    def __str__(self):
        if self.type_client == "particulier":
            return f'{self.nom.upper()} {self.prenom}'
        else:
            return self.raison_sociale