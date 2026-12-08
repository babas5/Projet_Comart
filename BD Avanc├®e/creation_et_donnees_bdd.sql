CREATE DATABASE IF NOT EXISTS BDD_PROJET_L2S4;
USE BDD_PROJET_L2S4;

DROP TABLE IF EXISTS Paiement, Facture, Realise, Activite, Prestation, Devis, Contrat, Collaborateur, Client;




-- TABLE CLIENT

CREATE TABLE IF NOT EXISTS Client (
    id_client INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(30),
    prenom VARCHAR(30),
    raison_sociale VARCHAR(100),
    adresse TEXT NOT NULL,
    tel VARCHAR(20) NOT NULL,
    email VARCHAR(50) NOT NULL UNIQUE,
    statut ENUM("prospect", "client", "ancien") NOT NULL,
    type_client ENUM("particulier", "entreprise") NOT NULL
);




-- TABLE COLLABORATEUR

CREATE TABLE IF NOT EXISTS Collaborateur (
    id_collaborateur INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(30) NOT NULL,
    prenom VARCHAR(30) NOT NULL,
    email VARCHAR(50) NOT NULL UNIQUE,
    mdp VARCHAR(255) NOT NULL
);




-- TABLE CONTRAT

CREATE TABLE IF NOT EXISTS Contrat (
    id_contrat INT AUTO_INCREMENT PRIMARY KEY,
    date_debut DATE NOT NULL,
    duree INT NOT NULL, -- en mois
    nb_publication INT NOT NULL,
    periodicite ENUM("hebdomadaire", "mensuelle", "annuelle"),
    montant_global DECIMAL(10,2) NOT NULL,
    conditions_paiement VARCHAR(255) NOT NULL
);




-- TABLE DEVIS

CREATE TABLE IF NOT EXISTS Devis (
    id_devis INT AUTO_INCREMENT PRIMARY KEY,
    description TEXT NOT NULL,
    quantites_prevues_photos INT NOT NULL,
    quantites_prevues_videos INT NOT NULL,
    details_couts TEXT NOT NULL,
    prix_total DECIMAL(10,2) NOT NULL,
    date_emission DATE NOT NULL,
    date_validite DATE NOT NULL,
    statut ENUM("en attente", "accepté", "refusé", "expiré") NOT NULL,
    id_client INT NOT NULL,
    id_collaborateur INT NOT NULL,
    id_contrat INT,
    FOREIGN KEY (id_client) REFERENCES Client(id_client),
    FOREIGN KEY (id_collaborateur) REFERENCES Collaborateur(id_collaborateur),
    FOREIGN KEY (id_contrat) REFERENCES Contrat(id_contrat)
);




-- TABLE PRESTATION

CREATE TABLE IF NOT EXISTS Prestation (
    id_prestation INT AUTO_INCREMENT PRIMARY KEY,
    libelle VARCHAR(255) NOT NULL,
    nb_photos INT NOT NULL,
    nb_videos INT NOT NULL,
    date_prevue DATE NOT NULL,
    date_effective DATE,
    lieu VARCHAR(255),
    type_prestation VARCHAR(255) NOT NULL,
    id_contrat INT NOT NULL,
    FOREIGN KEY (id_contrat) REFERENCES Contrat(id_contrat)
);




-- TABLE ACTIVITE

CREATE TABLE IF NOT EXISTS Activite (
    id_activite INT AUTO_INCREMENT PRIMARY KEY,
    type_activite VARCHAR(100) NOT NULL,
    date_prevue DATE NOT NULL,
    duree_estimee INT NOT NULL, -- en minutes
    statut ENUM("prévue", "en cours", "terminée") NOT NULL,
    id_prestation INT NOT NULL,
    FOREIGN KEY (id_prestation) REFERENCES Prestation(id_prestation)
);




-- TABLE REALISE 

CREATE TABLE IF NOT EXISTS Realise (
    id_collaborateur INT NOT NULL,
    id_activite INT NOT NULL,
    PRIMARY KEY (id_collaborateur, id_activite),
    FOREIGN KEY (id_collaborateur) REFERENCES Collaborateur(id_collaborateur),
    FOREIGN KEY (id_activite) REFERENCES Activite(id_activite)
);




-- TABLE FACTURE

CREATE TABLE IF NOT EXISTS Facture (
    id_facture INT AUTO_INCREMENT PRIMARY KEY,
    num VARCHAR(30) NOT NULL UNIQUE,
    date_emission DATE NOT NULL,
    montant_total DECIMAL(10,2) NOT NULL,
    etat ENUM("en attente", "payée", "partiellement payée") NOT NULL,
    id_contrat INT NOT NULL,
    FOREIGN KEY (id_contrat) REFERENCES Contrat(id_contrat)
);




-- TABLE PAIEMENT

CREATE TABLE IF NOT EXISTS Paiement (
    id_paiement INT AUTO_INCREMENT PRIMARY KEY,
    date_paiement DATE NOT NULL,
    montant DECIMAL(10,2) NOT NULL,
    id_facture INT NOT NULL,
    FOREIGN KEY (id_facture) REFERENCES Facture(id_facture)
);


-- ------------------------------------------------------------------------------------------------------------------------

USE BDD_PROJET_L2S4;



-- COLLABORATEURS

INSERT INTO Collaborateur (nom, prenom, email, mdp) VALUES
('Dupont', 'Marie', 'marie.dupont@comart.fr', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3'),
('Martin', 'Thomas', 'thomas.martin@comart.fr', 'b3a8e0e1f9ab1bfe3a36f231f676f78bb28a2c9b5be0b39a8985d75f1dc0b6f7'),
('Bernard', 'Sophie', 'sophie.bernard@comart.fr', 'c1d7f88c2c38a93c63fa63c4e0c0c2a4b0e9e6c3f5d7a9b1c3e5f7a9b1c3e5f7'),
('Admin','Super','admin@comart.fr','03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4');



-- CLIENTS
-- 2 particuliers, 2 entreprises, statuts variés

INSERT INTO Client (nom, prenom, raison_sociale, adresse, tel, email, statut, type_client) VALUES
('Durand', 'Jean', NULL, '12 rue des Lilas, 75001 Paris', '0601020304', 'jean.durand@email.fr', 'prospect', 'particulier'),
('Petit', 'Claire', NULL, '5 avenue Foch, 69001 Lyon', '0612131415', 'claire.petit@email.fr', 'client', 'particulier'),
(NULL, NULL, 'TechCorp SAS', '30 rue de la Paix, 75002 Paris', '0145678901', 'contact@techcorp.fr', 'client', 'entreprise'),
(NULL, NULL, 'Events Plus', '8 boulevard Haussmann, 75009 Paris', '0156789012', 'contact@eventsplus.fr', 'ancien', 'entreprise');



-- CONTRATS
-- Contrat 1 : en cours (jan 2026 → jan 2027) → TechCorp
-- Contrat 2 : en cours (mar 2026 → sep 2026) → Claire Petit
-- Contrat 3 : terminé (jan 2025 → jul 2025) → Events Plus

INSERT INTO Contrat (date_debut, duree, nb_publication, periodicite, montant_global, conditions_paiement) VALUES
('2026-01-01', 12, 24, 'mensuelle', 8000.00, 'Paiement en 2 fois'),
('2026-03-01', 6, 12, 'mensuelle', 3000.00, 'Paiement unique à réception'),
('2025-01-01', 6, 1, NULL, 2000.00, 'Paiement unique à la signature');



-- DEVIS
-- Devis 1,2,3 : acceptés → liés à un contrat
-- Devis 4,5 : en attente, sans contrat → "devis en cours sans contrat"
-- Devis 6 : refusé → pour le taux de conversion

INSERT INTO Devis (description, quantites_prevues_photos, quantites_prevues_videos, details_couts, prix_total, date_emission, date_validite, statut, id_client, id_collaborateur, id_contrat) VALUES
('Stratégie communication annuelle réseaux sociaux TechCorp', 200, 24, 'Photos: 4000€, Vidéos: 4000€', 8000.00, '2025-12-01', '2025-12-31', 'accepté', 3, 1, 1),
('Shooting et vidéos promotionnelles semestre Claire Petit', 100, 12, 'Photos: 1500€, Vidéos: 1500€', 3000.00, '2026-02-01', '2026-02-28', 'accepté', 2, 2, 2),
('Couverture photo et vidéo mariage Events Plus', 300, 1, 'Photos: 1800€, Vidéo: 200€', 2000.00, '2024-11-01', '2024-11-30', 'accepté', 4, 1, 3),
('Shooting produits catalogue automne - Jean Durand', 50, 0, 'Photos produits: 1200€', 1200.00, '2026-04-01', '2026-04-30', 'en attente', 1, 2, NULL),
('Pack réseaux sociaux trimestriel - TechCorp', 30, 6, 'Photos: 600€, Vidéos: 900€', 1500.00, '2026-03-15', '2026-05-15', 'en attente', 3, 3, NULL),
('Reportage conférence annuelle - Claire Petit', 100, 2, 'Photos: 800€, Vidéos: 400€', 1200.00, '2026-02-01', '2026-03-01', 'refusé', 2, 1, NULL);



-- PRESTATIONS
-- Prestation 1 : terminée (contrat 1)
-- Prestation 2 : en cours cette semaine (contrat 1)

-- Prestation 3 : terminée (contrat 2)
-- Prestation 4 : terminée (contrat 3)

INSERT INTO Prestation (libelle, nb_photos, nb_videos, date_prevue, date_effective, lieu, type_prestation, id_contrat) VALUES
('Shooting mensuel produits TechCorp - Avril 2026', 20, 2, '2026-04-15', '2026-04-15', 'Studio Paris 2e', 'communication régulière', 1),
('Shooting mensuel produits TechCorp - Mai 2026', 20, 2, '2026-05-15', NULL, 'Studio Paris 2e', 'communication régulière', 1),
('Tournage vidéo promotionnelle Claire Petit', 10, 3, '2026-03-20', '2026-03-20', 'Lyon, Centre commercial', 'communication régulière', 2),
('Couverture photo et vidéo mariage Events Plus', 300, 1, '2025-06-14', '2025-06-14', 'Château de Versailles', 'mariage', 3);



-- ACTIVITES
-- Activités 5, 6, 7 : cette semaine (24, 25, 26 avril 2026)
-- → Permet de répondre à "activités à réaliser cette semaine"
-- Activités 8, 9 : prestation 3 terminée → statut terminée
-- Activités 10, 11, 12 : prestation 4 terminée → statut terminée

INSERT INTO Activite (type_activite, date_prevue, duree_estimee, statut, id_prestation) VALUES
-- Prestation 1 (terminée - avril)
('Déplacement sur site', '2026-04-15', 60, 'terminée', 1),
('Prise de vue', '2026-04-15', 180, 'terminée', 1),
('Retouche photo', '2026-04-16', 240, 'terminée', 1),
('Montage vidéo', '2026-04-17', 300, 'terminée', 1),
-- Prestation 2 (cette semaine !)
('Préparation matériel', '2026-04-24', 60, 'terminée', 2),
('Déplacement sur site', '2026-04-25', 60, 'en cours', 2),
('Prise de vue', '2026-04-26', 180, 'prévue', 2),
-- Prestation 3 (terminée - mars 2026)
('Retouche photo', '2026-03-25', 120, 'terminée', 3),
('Publication contenu', '2026-03-28', 90, 'terminée', 3),
-- Prestation 4 (terminée - juin 2025)
('Prise de vue', '2025-06-14', 480, 'terminée', 4),
('Retouche photo', '2025-06-16', 360, 'terminée', 4),
('Montage vidéo', '2025-06-18', 300, 'terminée', 4);



-- REALISE

INSERT INTO Realise (id_collaborateur, id_activite) VALUES
(1, 1), (1, 2), -- Marie sur prestation 1
(2, 3), (2, 4), -- Thomas sur prestation 1
(3, 5), -- Sophie prépare le matériel (semaine)
(1, 6), (1, 7), -- Marie sur site cette semaine
(2, 8), (3, 9), -- Thomas et Sophie pour prestation 3
(1, 10), (2, 11), (3, 12); -- Marie, Thomas, Sophie pour prestation 4



-- FACTURES
-- FAC-2026-001 : partiellement payée (contrat 1)
-- FAC-2026-002 : payée (contrat 2) → CA mars 2026
-- FAC-2026-003 : en attente (contrat 1) → montant restant dû
-- FAC-2025-001 : payée (contrat 3, terminé)

INSERT INTO Facture (num, date_emission, montant_total, etat, id_contrat) VALUES
('FAC-2026-001', '2026-01-15', 5000.00, 'partiellement payée', 1),
('FAC-2026-002', '2026-03-05', 3000.00, 'payée', 2),
('FAC-2026-003', '2026-04-01', 3000.00, 'en attente', 1),
('FAC-2025-001', '2025-02-01', 2000.00, 'payée', 3);



-- PAIEMENTS
-- → Permet de calculer le montant restant dû par contrat
-- → Permet de calculer le CA par mois

INSERT INTO Paiement (date_paiement, montant, id_facture) VALUES
('2026-01-20', 2500.00, 1), -- paiement partiel FAC-2026-001 → restant = 2500€
('2026-03-10', 3000.00, 2), -- paiement total FAC-2026-002 → CA mars 2026 = 3000€
('2025-02-05', 2000.00, 4); -- paiement total FAC-2025-001