import utilisateur as mod_user
import depenses as mod_dep
import persistance as mod_pers

MENU = """
===== Gestion des dépenses personnelles =====
1. Gérer le profil utilisateur
2. Ajouter une dépense
3. Modifier une dépense
4. Supprimer une dépense
5. Afficher toutes les dépenses
6. Rechercher une dépense
7. Filtrer les dépenses
8. Afficher les statistiques
9. Sauvegarder les données
0. Quitter
"""
def lire_montant(texte, optionnel=False):
    while True:
        saisie = input(texte).strip().replace(",", ".")
        if optionnel and saisie == "":
            return None
        try:
            valeur = float(saisie)
            if valeur > 0:
                return valeur
            print("Erreur : le montant doit être positif.")
        except ValueError:
            print("Erreur : entrez un nombre (ex. : 45.50).")


def lire_montant_filtre(texte):
    while True:
        try:
            valeur = float(input(texte).strip().replace(",", "."))
            if valeur >= 0:
                return valeur
            print("Erreur : valeur négative.")
        except ValueError:
            print("Erreur : entrez un nombre.")


def lire_date(texte, optionnel=False):
    while True:
        saisie = input(texte).strip()
        if optionnel and saisie == "":
            return None
        if mod_dep.date_valide(saisie):
            return saisie
        print("Erreur : date invalide (format AAAA-MM-JJ, ex. : 2026-12-01).")


def lire_texte(texte, optionnel=False):
    while True:
        saisie = input(texte).strip()
        if saisie or optionnel:
            return saisie if saisie else None
        print("Erreur : ce champ ne peut pas être vide.")


def lire_numero(texte):
    while True:
        saisie = input(texte).strip()
        if saisie.isdigit():
            return int(saisie)
        print("Erreur : entrez un numéro entier.")

def gerer_profil(utilisateur):
    print("\n1. Saisir  2. Afficher  3. Modifier  0. Retour")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        mod_user.saisir_utilisateur(utilisateur)
        return True
    elif choix == "2":
        mod_user.afficher_utilisateur(utilisateur)
    elif choix == "3":
        mod_user.modifier_utilisateur(utilisateur)
        return True
    elif choix != "0":
        print("Choix invalide.")
    return False


def ajouter(liste):
    montant = lire_montant("Montant : ")
    categorie = lire_texte("Catégorie : ")
    date = lire_date("Date (AAAA-MM-JJ) : ")
    description = lire_texte("Description : ")
    d = mod_dep.ajouter_depense(liste, montant, categorie, date, description)
    if d is None:
        print("Erreur : dépense non ajoutée (date ou montant invalide).")
    print(f"Dépense n° {d['numero']} ajoutée.")


def modifier(liste):
    numero = lire_numero("Numéro de la dépense à modifier : ")
    i = mod_dep.rechercher_depense(liste, numero)
    if i == -1:
        print("Dépense introuvable.")
        return
    d = liste[i]
    print("Laissez vide pour conserver la valeur actuelle.")
    montant = lire_montant(f"Montant [{d['montant']:.2f}] : ", optionnel=True)
    categorie = lire_texte(f"Catégorie [{d['categorie']}] : ", optionnel=True)
    date = lire_date(f"Date [{d['date']}] : ", optionnel=True)
    description = lire_texte(f"Description [{d['description']}] : ", optionnel=True)
    mod_dep.modifier_depense(liste, numero, montant, categorie, date, description)
    print("Dépense modifiée.")


def supprimer(liste):
    numero = lire_numero("Numéro de la dépense à supprimer : ")
    if mod_dep.supprimer_depense(liste, numero):
        print("Dépense supprimée.")
    else:
        print("Dépense introuvable.")


def rechercher(liste):
    numero = lire_numero("Numéro de la dépense à rechercher : ")
    i = mod_dep.rechercher_depense(liste, numero)
    if i == -1:
        print("Dépense introuvable.")
    else:
        print(f"Dépense trouvée à l'indice {i} de la liste :")
        mod_dep.afficher_depenses([liste[i]])


def filtrer(liste):
    print("\n1. Par période  2. Par catégorie  3. Par montant  0. Retour")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        debut = lire_date("Date de début (AAAA-MM-JJ) : ")
        fin = lire_date("Date de fin (AAAA-MM-JJ) : ")
        if debut > fin:
            debut, fin = fin, debut
        resultat = mod_dep.filtrer_par_periode(liste, debut, fin)
    elif choix == "2":
        categorie = lire_texte("Catégorie : ")
        resultat = mod_dep.filtrer_par_categorie(liste, categorie)
    elif choix == "3":
        mini = lire_montant_filtre("Montant minimum : ")
        maxi = lire_montant_filtre("Montant maximum : ")
        if mini > maxi:
            mini, maxi = maxi, mini
        resultat = mod_dep.filtrer_par_montant(liste, mini, maxi)
    else:
        if choix != "0":
            print("Choix invalide.")
        return
    mod_dep.afficher_depenses(resultat)


def statistiques(liste):
    if not liste:
        print("Aucune dépense : pas de statistiques.")
        return
    print("----- Statistiques -----")
    print(f"Montant total   : {mod_dep.total_depenses(liste):.2f}$")
    print(f"Dépense moyenne : {mod_dep.depense_moyenne(liste):.2f}$")
    m = mod_dep.depense_maximale(liste)
    print(f"Dépense maximale: {m['montant']:.2f}$ ({m['categorie']} - {m['description']}, {m['date']})")
    print("Total par catégorie :")
    for cat, total in mod_dep.total_par_categorie(liste).items():
        print(f"  - {cat}: {total:.2f}$")


def sauvegarder(utilisateur, liste):
    mod_pers.sauvegarder_utilisateur(utilisateur)
    mod_pers.sauvegarder_depenses(liste)
    print("Données sauvegardées.")


utilisateur = mod_pers.lire_utilisateur()
liste_depenses = mod_pers.charger_depenses()
if utilisateur or liste_depenses:
    print(f"Données chargées : {len(liste_depenses)} dépense(s).")
modifie = False

while True:
    print(MENU)
    choix = input("Votre choix : ").strip()

    if choix == "1":
        if gerer_profil(utilisateur):
                modifie = True
    elif choix == "2":
        ajouter(liste_depenses); modifie = True
    elif choix == "3":
        modifier(liste_depenses); modifie = True
    elif choix == "4":
        supprimer(liste_depenses); modifie = True
    elif choix == "5":
        mod_dep.afficher_depenses(liste_depenses)
    elif choix == "6":
        rechercher(liste_depenses)
    elif choix == "7":
        filtrer(liste_depenses)
    elif choix == "8":
        statistiques(liste_depenses)
    elif choix == "9":
        sauvegarder(utilisateur, liste_depenses); modifie = False
    elif choix == "0":
        if modifie:
            rep = input("Des changements ne sont pas sauvegardés. Sauvegarder ? (o/n) : ").strip().lower()
            if rep == "o":
                sauvegarder(utilisateur, liste_depenses)
        print("Au revoir !")
        break
    else:
        print("Choix invalide. Veuillez entrer un nombre entre 0 et 9.")


