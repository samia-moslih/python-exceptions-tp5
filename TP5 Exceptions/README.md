# TP 5 — Gestion des exceptions

## Présentation

Ce TP met en pratique les exceptions intégrées et personnalisées dans trois situations : un compte bancaire, un système de réservation et un import CSV.

## Objectifs pédagogiques

- Créer et intercepter des exceptions métier avec `try` / `except`.
- Organiser plusieurs erreurs dans une hiérarchie d’exceptions.
- Valider les données avant de modifier l’état d’un objet.
- Séparer les règles métier des messages destinés à l’utilisateur.
- Lire un CSV et signaler les lignes incorrectes.
- Vérifier les comportements avec des tests unitaires.

## Exercices et étapes

### Exercice 1 — Compte bancaire

`compte.py` définit `CompteBancaire`, `TransactionException`, `SoldeInsuffisantException` et `MontantInvalideException`. Les dépôts et retraits valident le montant avant toute modification du solde. `main.py` illustre les exceptions ; `tests_compte.py` couvre les opérations valides et invalides.

### Exercice 2 — Réservations d’événements

`reservation.py` définit `Evenement` et une hiérarchie d’exceptions pour le nom client, le nombre de places et la capacité. Les tentatives acceptées et refusées sont consignées dans `reservations.log`. `main.py` présente différents cas ; `tests_reservation.py` vérifie les règles de réservation.

### Exercice 3 — Import CSV sécurisé

`csv_reader.py` fournit `charger_csv(chemin)`, qui lit les colonnes `id;nom;prix`, ignore les lignes vides et retourne des dictionnaires. Des exceptions distinguent le fichier absent, les lignes mal formées et les prix invalides. `main.py` affiche des messages adaptés et consigne les erreurs dans `erreurs.log`. `tests_csv.py` couvre les principaux scénarios.
