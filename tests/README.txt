Mini-projet : Maison Intelligente

Membres du projet:
AMRANE Abdelkader

1. Contexte
Ce mini-projet, réalisé dans le cadre du module Programming Fundamentals and Technics, a pour objectif de mettre en pratique les notions fondamentales de programmation vues en cours.
Le thème choisi est la maison intelligente, permettant de simuler des capteurs pour la température, la détection de fumée et le mouvement.

2. Fonctionnalités
Simulation des capteurs : température, fumée et mouvement.
Analyse des anomalies : détection si la température est trop élevée, si de la fumée est présente, ou si un mouvement est détecté.
Stockage des mesures dans MongoDB (local).
Tests unitaires avec Pytest pour vérifier le fonctionnement de chaque module.
Vérification de la qualité du code avec Flake8.

3. Structure du projet
Mokrane/
├─ main.py
├─ modules/
│  ├─ __init__.py
│  ├─ capteurs.py
│  ├─ detect.py
│  └─ mongo.py
└─ tests/
   ├─ test_capteurs.py
   ├─ test_detect.py
   └─ test_mongo.py

modules/ → Contient les classes pour les capteurs, l’analyse et la base de données.
tests/ → Contient les tests unitaires Pytest.
main.py → Script principal pour exécuter la simulation.

4. Prérequis
Python 3.8+
MongoDB installé en local
Bibliothèques Python :
pip install pymongo pytest flake8

5. Utilisation
Lancer le script principal :
python main.py
Les mesures sont stockées dans la base de données maison_intelligente, collection mesures.
Les anomalies apparaissent dans le champ anomalies (liste vide si aucune).

6. Tests unitaires
Pour exécuter tous les tests :
pytest
Vérifie que les capteurs, l’analyse des anomalies et la connexion MongoDB fonctionnent correctement.

7. Qualité du code
Pour vérifier la conformité avec PEP8 :
flake8 modules/ tests/ main.py
Corrige les éventuelles erreurs de style et de formatage.
