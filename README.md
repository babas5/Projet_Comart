# Com'Art – Gestion d'activité

Application de bureau en Python (Tkinter) connectée à une base MySQL pour gérer l'activité d'une société de services : clients, devis, contrats, prestations, facturation et paiements.

Projet réalisé en groupe dans le cadre de la L2 (Bases de données avancées + Programmation Python).

## Fonctionnalités

- Connexion des collaborateurs (mots de passe hachés en SHA-256)
- Gestion des clients (particuliers / entreprises) et de leurs devis
- Suivi des contrats, prestations et activités réalisées
- Facturation et enregistrement des paiements
- Gestion des collaborateurs (onglet admin)
- Export CSV

## Structure

```
BD Avancée/
  creation_et_donnees_bdd.sql   # création de la base + jeu de données
  requetes.sql                  # requêtes d'analyse
programmation Python/src/
  domaine/                      # classes métier
  DAO/                          # accès à la base (DAOSession = connexion)
  vues/                         # interface Tkinter (onglets + popups)
Modeles bdd.pdf                 # modèles conceptuel et logique
```

## Lancer le projet

1. Créer la base dans MySQL / MariaDB :
   ```
   mysql -u root < "BD Avancée/creation_et_donnees_bdd.sql"
   ```
2. Installer les dépendances :
   ```
   pip install mysql-connector-python platformdirs
   ```
3. Si besoin, adapter les identifiants MySQL dans `src/DAO/DAOSession.py` (par défaut `root` sans mot de passe sur `127.0.0.1:3306`).
4. Lancer l'application :
   ```
   cd "programmation Python/src"
   python vues/mainwindow.py
   ```

Compte de test : `admin@comart.fr` / `1234`
