import csv
from pathlib import Path


class CsvException(Exception):
    """Classe de base pour les erreurs d’import CSV."""


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin: str | Path) -> list[dict[str, str | float]]:
    """Charge un CSV `id;nom;prix` et valide chacune de ses lignes."""
    chemin = Path(chemin)
    try:
        fichier = chemin.open("r", encoding="utf-8-sig", newline="")
    except FileNotFoundError as erreur:
        raise FichierIntrouvableException(f"Fichier introuvable : {chemin}") from erreur

    articles: list[dict[str, str | float]] = []
    with fichier:
        lecteur = csv.reader(fichier, delimiter=";")
        for numero_ligne, colonnes in enumerate(lecteur, start=1):
            if not colonnes or all(not valeur.strip() for valeur in colonnes):
                continue
            if [valeur.strip().casefold() for valeur in colonnes] == ["id", "nom", "prix"]:
                continue
            if len(colonnes) != 3:
                raise LigneInvalideException(
                    f"Ligne {numero_ligne} : 3 colonnes attendues (id;nom;prix), "
                    f"{len(colonnes)} reçue(s)."
                )

            identifiant, nom, prix_texte = (valeur.strip() for valeur in colonnes)
            if not identifiant or not nom:
                raise LigneInvalideException(
                    f"Ligne {numero_ligne} : l’identifiant et le nom sont obligatoires."
                )
            try:
                prix = float(prix_texte)
            except ValueError as erreur:
                raise LigneInvalideException(
                    f"Ligne {numero_ligne} : le prix doit être numérique."
                ) from erreur
            if prix <= 0:
                raise PrixNegatifException(
                    f"Ligne {numero_ligne} : le prix doit être supérieur à zéro."
                )

            articles.append({"id": identifiant, "nom": nom, "prix": prix})

    return articles
