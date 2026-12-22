# ============================================================
# app.py — Frontend Flask
# GameZone Inc. — visualisation des ventes
# ============================================================
# À METTRE À JOUR (Parties A et B) : ce fichier utilise encore
# l'ancienne API de magasin.py. Suivez les TODO ci-dessous.
# Le reste du fichier (_vers_dict, route) ne change pas.
# ============================================================
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template
# TODO (Partie B) : remplacer enregistrer_vente, total_par_categorie et
# historique par RegistreVentes (importé depuis magasin)
from magasin import (Employe, Succursale, Region, Compagnie,
                     enregistrer_vente, total_par_categorie, historique)

app = Flask(__name__)


# ── Données : ventes ───────────────────────────────────────
# TODO (Partie B) : remplacer chaque appel à enregistrer_vente(...)
# par RegistreVentes().enregistrer(...)

enregistrer_vente("Alice",  59.99, "Jeux vidéo")
enregistrer_vente("Alice",  24.50, "Cartes à collectionner")
enregistrer_vente("Alice", 119.00, "Jeux vidéo")
enregistrer_vente("Bob",    89.99, "Jeux vidéo")
enregistrer_vente("Bob",    34.25, "Jeux de société")
enregistrer_vente("Carol",  44.00, "Jeux de société")
enregistrer_vente("Carol",  12.75, "Cartes à collectionner")
enregistrer_vente("David",  79.99, "Jeux vidéo")
enregistrer_vente("David",  19.99, "Cartes à collectionner")
enregistrer_vente("Emma",   64.50, "Jeux de société")
enregistrer_vente("Emma",   29.99, "Jeux vidéo")
enregistrer_vente("Félix",  15.00, "Cartes à collectionner")


# ── Données : hiérarchie ───────────────────────────────────
# TODO (Partie A) : remplacer ajouter_employe(...), ajouter_succursale(...)
# et ajouter_region(...) par ajouter(...)

montreal = Succursale("Montréal-Centre")
montreal.ajouter(Employe("Alice"))
montreal.ajouter(Employe("Bob"))

laval = Succursale("Laval")
laval.ajouter(Employe("Carol"))

quebec_ville = Succursale("Québec-Ville")
quebec_ville.ajouter(Employe("David"))

ottawa = Succursale("Ottawa")
ottawa.ajouter(Employe("Emma"))
ottawa.ajouter(Employe("Félix"))

region_quebec = Region("Québec")
region_quebec.ajouter(montreal)
region_quebec.ajouter(laval)
region_quebec.ajouter(quebec_ville)

region_ontario = Region("Ontario")
region_ontario.ajouter(ottawa)

compagnie = Compagnie("GameZone Inc.")
compagnie.ajouter(region_quebec)
compagnie.ajouter(region_ontario)


# ── Helpers ────────────────────────────────────────────────

def _argent(valeur: float) -> str:
    return f"{valeur:,.2f} $".replace(",", " ")


def _vers_dict(composant, niveau=0):
    icones = {Employe: "👤", Succursale: "🏬", Region: "🗺️", Compagnie: "🏢"}
    node = {
        "nom":          composant.nom,
        "icone":        icones.get(type(composant), "•"),
        "niveau":       niveau,
        "ventes":       _argent(composant.ventes_totales()),
        "transactions": composant.nombre_transactions(),
        "enfants":      [],
    }
    # NOTE : ce frontend s'attend à ce que les composites stockent leurs enfants
    # dans self._enfants (interface Composite). Tant que vous n'avez pas réusiné
    # Succursale, Region et Compagnie avec le patron Composite, les sous-éléments
    # n'apparaîtront pas dans l'arbre — c'est normal à ce stade.
    for e in getattr(composant, "_enfants", []):
        node["enfants"].append(_vers_dict(e, niveau + 1))
    return node


# ── Route ──────────────────────────────────────────────────

@app.route("/")
def index():
    # TODO (Partie B) : utiliser RegistreVentes().total_par_categorie()
    # et RegistreVentes().historique()
    categories = [
        {"nom": nom, "total": _argent(total)}
        for nom, total in sorted(total_par_categorie().items())
    ]
    return render_template(
        "index.html",
        arbre=_vers_dict(compagnie),
        total=_argent(compagnie.ventes_totales()),
        nb_transactions=compagnie.nombre_transactions(),
        categories=categories,
        nb_historique=len(historique()),
    )


if __name__ == "__main__":
    app.run(debug=True)
