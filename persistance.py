import json
import os

FICHIER_DEFAUT = "donnees.json"


def _lire_fichier(fichier):
    vide = {"utilisateur": {}, "depenses": []}
    if not os.path.exists(fichier):
        return vide
    try:
        with open(fichier, "r", encoding="utf-8") as f:
            contenu = json.load(f)
    except (json.JSONDecodeError, OSError):
        print(f"Attention : le fichier {fichier} est illisible, données ignorées.")
        return vide
    if not isinstance(contenu, dict):
        return vide
    contenu.setdefault("utilisateur", {})
    contenu.setdefault("depenses", [])
    return contenu


def _ecrire_fichier(contenu, fichier):
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(contenu, f, ensure_ascii=False, indent=4)


def sauvegarder_utilisateur(utilisateur, fichier=FICHIER_DEFAUT):
    contenu = _lire_fichier(fichier)
    contenu["utilisateur"] = utilisateur
    _ecrire_fichier(contenu, fichier)


def lire_utilisateur(fichier=FICHIER_DEFAUT):
    return _lire_fichier(fichier)["utilisateur"]


def sauvegarder_depenses(depenses, fichier=FICHIER_DEFAUT):
    contenu = _lire_fichier(fichier)
    contenu["depenses"] = depenses
    _ecrire_fichier(contenu, fichier)


def charger_depenses(fichier=FICHIER_DEFAUT):
    return _lire_fichier(fichier)["depenses"]
