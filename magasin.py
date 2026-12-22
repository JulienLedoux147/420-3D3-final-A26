from abc import ABC, abstractmethod
# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================


# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================

class RegistreVentes():
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._ventes = []   # chaque vente : {"employe": str, "montant": float, "categorie": str}
        return cls._instance

    def enregistrer(cls, employe_nom: str, montant: float, categorie: str) -> None:
        cls._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})

    def total_par_categorie(cls) -> dict:
        totaux = {}
        for v in cls._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux

    def historique(cls) -> list:
        return list(cls._ventes)

    def ventes_par_employe(cls, employe_nom: str) -> float:
        total = 0.0
        for v in cls._ventes:
            if v["employe"] == employe_nom:
                total += v["montant"]
        return total

    def transactions_par_employe(cls, employe_nom: str) -> int:
        count = 0
        for v in cls._ventes:
            if v["employe"] == employe_nom:
                count += 1
        return count

registre = RegistreVentes()

# -----------------------------------------

class ComposantVente(ABC):

    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass

class CompositeVente(ComposantVente):

    def __init__(self):
        self._enfants: list[ComposantVente] = []

    def ventes_totales(self) -> float:
        return sum(e.ventes_totales() for e in self._enfants)

    def nombre_transactions(self) -> int:
        return sum(e.nombre_transactions() for e in self._enfants)

    def ajouter(self, enfant) -> None:
        self._enfants.append(enfant)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏬 Succursale : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._enfants:
            e.afficher(indent + 1)

# ============================================================
# Employe
# ============================================================

class Employe(ComposantVente):
    def __init__(self, nom: str):
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        registre.ventes_par_employe(self._nom)

    def nombre_transactions(self) -> int:
        registre.transactions_par_employe(self._nom)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Succursale
# ============================================================

class Succursale(CompositeVente):
    def __init__(self, nom: str):
        super().__init__()
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏬 Succursale : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._enfants:
            e.afficher(indent + 1)


# ============================================================
# Region
# ============================================================

class Region(CompositeVente):
    def __init__(self, nom: str):
        super().__init__()
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🗺️ Région : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for s in self._enfants:
            s.afficher(indent + 1)


# ============================================================
# Compagnie
# ============================================================

class Compagnie(CompositeVente):
    def __init__(self, nom: str):
        super().__init__()
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 Compagnie : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for r in self._enfants:
            r.afficher(indent + 1)


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Ventes
    registre.enregistrer("Alice", 59.99, "Jeux vidéo")
    registre.enregistrer("Alice", 24.50, "Cartes à collectionner")
    registre.enregistrer("Bob",   89.99, "Jeux vidéo")
    registre.enregistrer("Carol", 44.00, "Jeux de société")
    registre.enregistrer("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter(alice)
    montreal.ajouter(bob)

    laval = Succursale("Laval")
    laval.ajouter(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter(montreal)
    quebec.ajouter(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {registre.total_par_categorie()}")
