-- 1

SELECT 
    Contrat.id_contrat,
    Client.nom,
    Client.prenom,
    Client.raison_sociale,
    Contrat.montant_global,
    (Contrat.montant_global - SUM(Paiement.montant)) AS restant_du
FROM Contrat
JOIN Devis ON Contrat.id_contrat = Devis.id_contrat
JOIN Client ON Devis.id_client = Client.id_client
JOIN Facture ON Contrat.id_contrat = Facture.id_contrat
JOIN Paiement ON Facture.id_facture = Paiement.id_facture
WHERE Contrat.date_debut >= '2026-01-01'
GROUP BY 
    Contrat.id_contrat, 
    Client.nom, 
    Client.prenom, 
    Client.raison_sociale, 
    Contrat.montant_global;



-- 2 

SELECT SUM(montant) AS chiffre_affaires_mars
FROM Paiement
WHERE date_paiement >= '2026-03-01' 
AND date_paiement <= '2026-03-31';



-- 3

SELECT 
    Devis.id_devis, 
    Devis.description, 
    Devis.prix_total,
    Client.nom,
    Client.prenom,
    Client.raison_sociale
FROM Devis
JOIN Client ON Devis.id_client = Client.id_client
WHERE Devis.statut = 'en attente' 
AND Devis.id_contrat IS NULL;


-- 4

SELECT 
    Activite.type_activite, 
    Activite.date_prevue, 
    Collaborateur.nom, 
    Collaborateur.prenom
FROM Activite
JOIN Realise ON Activite.id_activite = Realise.id_activite
JOIN Collaborateur ON Realise.id_collaborateur = Collaborateur.id_collaborateur
WHERE Activite.date_prevue >= '2026-04-20' 
AND Activite.date_prevue <= '2026-04-26';



-- Requêtes des DAO de type SELECT uniquement :


-- Activite
SELECT * FROM Activite WHERE id_activite = %s

SELECT a.*, c.nom, c.prenom 
            FROM Activite a
            LEFT JOIN Realise r ON a.id_activite = r.id_activite
            LEFT JOIN Collaborateur c ON r.id_collaborateur = c.id_collaborateur
            WHERE a.id_prestation = %s



-- Client (il n'y en a pas)
SELECT * FROM Client



-- Collaborateur 

SELECT * FROM Collaborateur WHERE id_collaborateur = %s
SELECT * FROM Collaborateur WHERE email = %s
SELECT COUNT(*) as nb FROM Collaborateur WHERE email = %s
SELECT * FROM Collaborateur


-- Contrat
SELECT * FROM Contrat WHERE id_contrat = %s
SELECT * FROM Contrat


-- Devis
SELECT * FROM Devis WHERE id_client = %s


-- Facature
SELECT * FROM Facture WHERE id_facture = %s
SELECT * FROM Facture
SELECT f.* FROM Facture f
            JOIN Contrat c ON f.id_contrat = c.id_contrat
            WHERE c.id_client = %s
            ORDER BY f.date_emission DESC




-- Paiement 
SELECT * FROM Paiement WHERE id_paiement = %s
SELECT * FROM Paiement WHERE id_facture = %s


-- Prestation 
SELECT * FROM Prestation WHERE id_prestation = %s
SELECT * FROM Prestation WHERE id_contrat = %s
SELECT p.* FROM Prestation p
            JOIN Contrat c ON p.id_contrat = c.id_contrat
            WHERE c.id_client = %s
            ORDER BY p.date_prevue DESC


-- Realise 
SELECT * FROM Realise WHERE id_collaborateur = %s AND id_activite = %s
SELECT * FROM Realise WHERE id_activite = %s
SELECT * FROM Realise WHERE id_collaborateur = %s