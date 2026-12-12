import logging
from pathlib import Path

from csv_reader import (
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
    charger_csv,
)


if __name__ == "__main__":
    logging.basicConfig(
        filename=Path(__file__).with_name("erreurs.log"),
        level=logging.ERROR,
        format="%(asctime)s %(levelname)s %(message)s",
        encoding="utf-8",
    )
    fichier = Path(__file__).with_name("articles.csv")

    try:
        articles = charger_csv(fichier)
    except FichierIntrouvableException as erreur:
        print("Impossible de trouver le fichier :", erreur)
        logging.exception("Import CSV échoué")
    except LigneInvalideException as erreur:
        print("Format de ligne invalide :", erreur)
        logging.exception("Import CSV échoué")
    except PrixNegatifException as erreur:
        print("Prix invalide :", erreur)
        logging.exception("Import CSV échoué")
    except CsvException as erreur:
        print("Erreur lors de l’import :", erreur)
        logging.exception("Import CSV échoué")
    else:
        print(f"{len(articles)} article(s) importé(s) :")
        for article in articles:
            print(article)
