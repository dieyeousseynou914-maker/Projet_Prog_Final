CHAMPS = ["prenom", "nom", "age", "courriel"]


def _courriel_valide(courriel):
    if courriel.strip() == "" or " " in courriel:
        return False
    if courriel.count("@") != 1 :
        return False
    nom,domaine = courriel.split("@")
    if nom == "":
        return False
    parties = domaine.split(".")
    if len(parties) < 2:
        return False
    for partie in parties:
        if not partie or partie.startswith("-") or partie.endswith("-"):
            return False
    return True
def _lire_texte(texte):
    while True:
        valeur = input(texte).strip()
        if valeur:
            return valeur
        print("Erreur : ce champ ne peut pas être vide.")

def _lire_age(age):
    while True:
        valeur = input(age).strip()
        if valeur.isdigit() and 0 < int(valeur) < 130:
            return int(valeur)
        print("Erreur : l'âge doit être un entier entre 1 et 129.")

def _lire_courriel(message):
    while True:
        valeur = input(message).strip()
        if _courriel_valide(valeur):
            return valeur
        print("Erreur : courriel invalide (ex. : nom@domaine.com).")

def saisir_utilisateur(utilisateur):
    utilisateur["prenom"] = _lire_texte("Prénom : ")
    utilisateur["nom"] = _lire_texte("Nom : ")
    utilisateur["age"] = _lire_age("Âge : ")
    utilisateur["courriel"] = _lire_courriel("Courriel : ")

def afficher_utilisateur(utilisateur):
    if not utilisateur:
        print("Aucun profil utilisateur enregistré.")
        return
    print("----- Profil utilisateur -----")
    print(f"Prénom   : {utilisateur.get('prenom', '')}")
    print(f"Nom      : {utilisateur.get('nom', '')}")
    print(f"Âge      : {utilisateur.get('age', '')}")
    print(f"Courriel : {utilisateur.get('courriel', '')}")

def modifier_utilisateur(utilisateur):
    if not utilisateur:
        print("Aucun profil à modifier. Veuillez d'abord le saisir.")
        return
    for champ, etiquette in (
        ("prenom", "Prénom"),
        ("nom", "Nom"),
        ("age", "Âge"),
        ("courriel", "Courriel"),
    ):
        while True:
            modification = input(f"{etiquette} [{utilisateur[champ]}] : ").strip()
            if not modification:
                break
            if champ == "age":
                if modification.isdigit() and 0 < int(modification) < 130:
                    utilisateur[champ] = int(modification)
                    break
                print("Erreur : l'âge doit être un entier entre 1 et 129.")
            elif champ == "courriel":
                if _courriel_valide(modification):
                    utilisateur[champ] = modification
                    break
                print("Erreur : courriel invalide.")
            else:
                utilisateur[champ] = modification
                break
    print("Profil mis à jour.")