from datetime import datetime

def date_valide(date_txt):
    try:
        datetime.strptime(date_txt, "%Y-%m-%d")
        return True
    except (ValueError):
        return False

def prochain_numero(depenses):
    return max((d["numero"] for d in depenses), default=0) + 1

def ajouter_depense(depenses, montant, categorie, date, description):
    if not date_valide(date):
        return None
    try:
        float(montant)
    except(ValueError):
        return None
    depense = {
        "numero": prochain_numero(depenses),
        "montant": montant,
        "categorie": categorie,
        "date": date,
        "description": description,
    }
    depenses.append(depense)
    return depense
def rechercher_depense(depenses, numero):
    for i, depense in enumerate(depenses):
        if depense["numero"] == numero:
            return i
    return -1


def supprimer_depense(depenses, numero):
    i = rechercher_depense(depenses, numero)
    if i == -1:
        return False
    del depenses[i]
    return True


def modifier_depense(depenses, numero, montant=None, categorie=None,
                     date=None, description=None):
    i = rechercher_depense(depenses, numero)
    if i == -1:
        return False
    if montant is not None:
        depenses[i]["montant"] = float(montant)
    if categorie is not None:
        depenses[i]["categorie"] = categorie
    if date is not None:
        depenses[i]["date"] = date
    if description is not None:
        depenses[i]["description"] = description
    return True


def afficher_depenses(depenses):
    if not depenses:
        print("Aucune dépense à afficher.")
        return
    print(f"{'N°':>4} | {'Montant':>10} | {'Catégorie':<15} | {'Date':<10} | Description")
    print("-" * 70)
    for d in depenses:
        print(f"{d['numero']:>4} | {d['montant']:>9.2f}$ | {d['categorie']:<15} | "
              f"{d['date']:<10} | {d['description']}")

def filtrer_par_periode(depenses, date_debut, date_fin):
    return [d for d in depenses if date_debut <= d["date"] <= date_fin]

def filtrer_par_categorie(depenses, categorie):
    cible = categorie.strip().lower()
    return [d for d in depenses if d["categorie"].lower() == cible]


def filtrer_par_montant(depenses, montant_min, montant_max):
    return [d for d in depenses if montant_min <= d["montant"] <= montant_max]

def total_depenses(depenses):
    return round(sum(d["montant"] for d in depenses), 2)

def depense_moyenne(depenses):
    if not depenses:
        return 0.0
    return round(total_depenses(depenses) / len(depenses), 2)


def depense_maximale(depenses):
    if not depenses:
        return None
    return max(depenses, key=lambda d: d["montant"])

def total_par_categorie(depenses):
    totaux = {}
    for d in depenses:
        totaux[d["categorie"]] = round(totaux.get(d["categorie"], 0) + d["montant"], 2)
    return totaux
