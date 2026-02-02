import requests
import time
import csv
import sys
import os
from datetime import datetime
import json
from login_ing import get_login

"""
CONTEXTE MÉTIER :
Ce script a été créé pour pallier l'obsolescence des fichiers CSV fournis via FTP par l'atelier.
Initialement, les prix étaient calculés par des jointures sur plusieurs fichiers FTP, mais
ceux-ci présentaient souvent plusieurs mois de retard par rapport au site marchand.
Ce script utilise donc des extractions directes du site marchand pour mettre à jour
les prix d'options (OPT_PRICE) via l'API, garantissant des tarifs à jour.
Il gère également un système de versions servant de sauvegarde/snapshot.
"""

# Récupération des identifiants de connexion (API Key et Bearer Token)
headers = get_login()
if headers is None:
    input("Problème de login")
    sys.exit()

# Système de versioning : permet de stocker plusieurs versions identiques de tarifs
# en base de données pour pouvoir basculer de l'une à l'autre (système de sauvegarde).
version_opt = "28"
headers_update = headers
headers_update.update({'Content-Type': 'application/json'})

# Ouverture du fichier CSV contenant les nouveaux prix ou les entrées à ajouter
with open('opt_price_to_insert.csv', 'r', encoding='utf-8-sig', newline='') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
        # On ignore la ligne d'en-tête si le premier élément est "VERSION"
        if row[0] != "VERSION":
            ref_op_to_search = row[5]  # Correspond à ART_ID dans le CSV
            qtymax_op_to_search = row[12]  # Correspond à MAX_QTY
            # Formatage de la référence pour l'URL (remplacement des espaces par des +)
            ref_op_formatted = ref_op_to_search.replace(" ", "+")
			
            # Recherche des entrées existantes pour ce produit et cette version
            url_search = f"https://api.imprimerie-europeenne.com/v1/workshop/online-printer-art-opt-price?page=1&limit=1500&order=MAX_QTY&search={ref_op_formatted}&version={version_opt}"
            response_opt = requests.get(url_search, headers=headers_update)
            
            if response_opt.status_code != 200:
                print("Impossible de récupérer les infos de OPT_PRICE.")
                input("Appuyez sur Entrée pour fermer la console...")
                sys.exit()
            else:
                # Si le produit existe déjà dans la base pour cette version
                if len(response_opt.json()["data"]) > 0:
                    # On vérifie si la quantité maximale (MAX_QTY) spécifiée existe déjà
                    liste_max_qty = []
                    for line in response_opt.json()["data"]:
                        liste_max_qty.append(line["MAX_QTY"])
                    
                    if qtymax_op_to_search not in liste_max_qty:
                        # Si la quantité n'existe pas, on crée une nouvelle entrée (Insertion via POST)
                        json_opt = {
							"VERSION": version_opt,
							"SHOPNUM": row[1],
							"ART_NUM": row[2],
							"ART_SIZE": row[3],
							"ART_COL": row[4],
							"ART_ID": row[5],
							"ART_NAME1": row[6],
							"ART_NAME2": row[7],
							"ART_NAME3": row[8],
							"SET_ROOT": row[9],
							"URL": row[10],
							"MIN_QTY": row[11],
							"MAX_QTY": row[12],
							"FF_BASE_NT": row[13],
							"NET": row[14],
							"FORCE_QTY": row[15],
							"PR_UNIT": row[16],
							"DISCOUNT": row[17],
							"SYS_MOD": row[18],
							"XMLSNIPPET": row[19]
                        }
                        json_str = json.dumps(json_opt)
                        url_insert_opt = "https://api.imprimerie-europeenne.com/v1/workshop/online-printer-art-opt-price"
                        response_post_opt = requests.post(url_insert_opt, headers=headers, data=json_str)
                        if response_post_opt.status_code == 201:
                            print("Insert ok")
                    
                    # Si la quantité existe déjà, on met à jour uniquement le prix NET (Mise à jour via PUT)
                    else:
                        data_opt_price = response_opt.json()["data"]
                        for value in data_opt_price:
                            if qtymax_op_to_search == value["MAX_QTY"]:
                                id_opt = value["id"]
                                url_update_opt = f"https://api.imprimerie-europeenne.com/v1/workshop/online-printer-art-opt-price/{id_opt}"
                                json_opt = {
                                    "NET" : row[14]
								}
                                json_str = json.dumps(json_opt)
                                response_put_opt = requests.put(url_update_opt, headers=headers, data=json_str)
                                if response_put_opt.status_code == 200:
                                    print("Update ok")
                
                # Si le produit n'existe pas du tout pour cette version, on l'insère (Insertion via POST)
                else:
                    url_insert_opt = "https://api.imprimerie-europeenne.com/v1/workshop/online-printer-art-opt-price"
                    json_opt = {
						"VERSION": version_opt,
						"SHOPNUM": row[1],
						"ART_NUM": row[2],
						"ART_SIZE": row[3],
						"ART_COL": row[4],
						"ART_ID": row[5],
						"ART_NAME1": row[6],
						"ART_NAME2": row[7],
						"ART_NAME3": row[8],
						"SET_ROOT": row[9],
						"URL": row[10],
						"MIN_QTY": row[11],
						"MAX_QTY": row[12],
						"FF_BASE_NT": row[13],
						"NET": row[14],
						"FORCE_QTY": row[15],
						"PR_UNIT": row[16],
						"DISCOUNT": row[17],
						"SYS_MOD": row[18],
						"XMLSNIPPET": row[19]
                    }
                    json_str = json.dumps(json_opt)
                    response_post_opt = requests.post(url_insert_opt, headers=headers, data=json_str)
                    if response_post_opt.status_code == 201:
                        print("Insert ok")



