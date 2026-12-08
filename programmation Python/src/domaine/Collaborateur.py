# classe pour representer un employe de la boite
class Collaborateur:
    def __init__(self, id_collaborateur=None, nom="", prenom="", email="", mdp=""):
        self.id_collaborateur = id_collaborateur
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.mdp = mdp