#!/usr/bin/env python3
"""Affiche les 5 dernières quotes textuelles de DansTonChat.com"""

import sys
import time
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

import requests
from bs4 import BeautifulSoup

FEED_URL = "https://danstonchat.com/feed"
NB_QUOTES = 5
MAX_PAGES = 10          # garde-fou : on ne remonte pas indéfiniment
DELAI = 43200            # secondes entre deux rafraîchissements
HEADERS = {"User-Agent": "dtc.py (lecteur de quotes en terminal)"}
CONTENT_TAG = "{http://purl.org/rss/1.0/modules/content/}encoded"
BOLD, RESET = "\033[1m", "\033[0m"


def extraire_texte(item):
    """Renvoie le texte de la quote, ou None si c'est une quote en image."""
    categories = {c.text for c in item.findall("category")}
    if "Image" in categories:
        return None

    html = BeautifulSoup(item.findtext(CONTENT_TAG, ""), "html.parser")

    # WordPress peut transformer les emojis en <img> : on remet le caractère
    for emoji in html.select("img.wp-smiley"):
        emoji.replace_with(emoji.get("alt", ""))

    # Sécurité : image dont la catégorie aurait été oubliée
    if html.find(["img", "figure", "video", "iframe"]):
        return None

    for br in html.find_all("br"):
        br.replace_with("\n")
    for p in html.find_all("p"):
        p.append("\n")

    lignes = (ligne.strip() for ligne in html.get_text().splitlines())
    return "\n".join(ligne for ligne in lignes if ligne) or None


def recuperer_quotes(nb=NB_QUOTES):
    """Parcourt les pages du flux jusqu'à obtenir nb quotes textuelles."""
    quotes, vus = [], set()

    with requests.Session() as session:
        session.headers.update(HEADERS)

        for page in range(1, MAX_PAGES + 1):
            reponse = session.get(FEED_URL, params={"paged": page}, timeout=15)
            if reponse.status_code == 404:      # plus de pages
                break
            reponse.raise_for_status()

            # .content (octets) : l'encodage est lu dans le XML
            items = ET.fromstring(reponse.content).findall("./channel/item")
            nouveaux = [i for i in items if i.findtext("link") not in vus]
            if not nouveaux:
                break

            for item in nouveaux:
                lien = item.findtext("link")
                vus.add(lien)
                texte = extraire_texte(item)
                if texte is None:
                    continue

                quotes.append({
                    "titre": item.findtext("title", "Sans titre"),
                    "date": parsedate_to_datetime(item.findtext("pubDate")),
                    "lien": lien,
                    "texte": texte,
                })
                if len(quotes) == nb:
                    return quotes

    return quotes


def afficher(quotes):
    print("\033[H\033[2J\033[3J", end="", flush=True)   # efface l'écran et l'historique
    print(f"\n{BOLD}   LES {len(quotes)} DERNIÈRES QUOTES DE 🐈 DansTonChat.com 😺{RESET}\n")

    for q in reversed(quotes):         # la plus récente en bas
        print("-" * 50)
        print(f"{BOLD}    {q['titre']}{RESET}\n")
        print(q["texte"])
        print(f"\n{q['date']:%d/%m/%Y}  {q['lien']}")
    print("-" * 50)


def main():
    # Force l'UTF-8, même si le terminal est configuré autrement
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    while True:
        try:
            quotes = recuperer_quotes()
            if quotes:
                afficher(quotes)
            else:
                print("Aucune quote textuelle trouvée.")
        except (requests.RequestException, ET.ParseError) as erreur:
            print(f"Impossible de récupérer les quotes : {erreur}")
        time.sleep(DELAI)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nÀ bientôt !")
