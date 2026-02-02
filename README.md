# Update OPT Price

## Problématique Métier

Initialement, l'atelier mettait à disposition des fichiers CSV via un serveur FTP. Chaque fichier avait une utilité distincte et leur combinaison (via des `LEFT JOIN`) permettait de calculer le prix total (prix de base + options + quantité).

Cependant, ces fichiers FTP n'étaient pas mis à jour régulièrement, parfois pendant plusieurs mois, créant un décalage important avec les prix réels affichés sur leur site marchand. Pour corriger ces écarts de prix, ce script a été mis en œuvre afin d'effectuer des mises à jour à partir d'extractions directes réalisées sur leur site, garantissant ainsi la justesse des tarifs.

Ce script Python permet d'automatiser la mise à jour et l'insertion des prix d'options (`OPT_PRICE`) pour le workshop de l'Imprimerie Européenne à partir d'un fichier CSV.

## Fonctionnalités

- **Recherche automatique** : Vérifie si le produit et la quantité existent déjà dans la base pour la version sélectionnée.
- **Mise à jour intelligente** : Si l'entrée existe pour cette version, seul le prix `NET` est mis à jour.
- **Insertion automatique** : Si l'entrée n'existe pas, une nouvelle ligne est créée.
- **Gestion de versions (Sauvegarde)** : Le système permet de stocker des versions identiques de configurations de prix. Cela fonctionne comme un système de sauvegarde/snapshot, permettant de choisir quelle version de tarifs afficher sur le site.

## Prérequis

- Python 3.x
- Les dépendances listées dans `requirements.txt`

## Installation

1. Clonez ou copiez les fichiers dans votre répertoire de travail.
2. Installez les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

## Utilisation

1. Assurez-vous que le fichier `opt_price_to_insert.csv` est présent et contient les données à traiter.
2. Vérifiez que `login_ing.py` et `config.data` sont configurés pour l'authentification.
3. Lancez le script :
   ```bash
   python update_opt_price.py
   ```

## Structure des fichiers

- `update_opt_price.py` : Script principal commenté.
- `login_ing.py` : Module gérant la connexion à l'API.
- `opt_price_to_insert.csv` : Fichier de données source.
- `requirements.txt` : Liste des bibliothèques Python nécessaires.
- `.gitignore` : Liste des fichiers à exclure du versionnage.
