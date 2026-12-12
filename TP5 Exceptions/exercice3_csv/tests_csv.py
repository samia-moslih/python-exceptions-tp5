import tempfile
import unittest
from pathlib import Path

from csv_reader import (
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
    charger_csv,
)


class TestChargerCsv(unittest.TestCase):
    def charger_texte(self, contenu: str) -> list[dict[str, str | float]]:
        fichier = tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".csv", delete=False
        )
        try:
            fichier.write(contenu)
            fichier.close()
            self.addCleanup(Path(fichier.name).unlink, missing_ok=True)
            return charger_csv(fichier.name)
        except Exception:
            fichier.close()
            Path(fichier.name).unlink(missing_ok=True)
            raise

    def test_charge_trois_articles_et_ignore_ligne_vide(self) -> None:
        resultat = self.charger_texte(
            "id;nom;prix\nA1;Clavier;10.5\n\nA2;Souris;20\nA3;Écran;30\n"
        )
        self.assertEqual(len(resultat), 3)
        self.assertEqual(resultat[0], {"id": "A1", "nom": "Clavier", "prix": 10.5})

    def test_fichier_absent(self) -> None:
        chemin = Path(tempfile.gettempdir()) / "ce_fichier_csv_n_existe_pas_58921.csv"
        chemin.unlink(missing_ok=True)
        with self.assertRaises(FichierIntrouvableException):
            charger_csv(chemin)

    def test_nombre_de_colonnes_incorrect(self) -> None:
        with self.assertRaises(LigneInvalideException):
            self.charger_texte("A1;Clavier\n")

    def test_prix_non_numerique(self) -> None:
        with self.assertRaises(LigneInvalideException):
            self.charger_texte("A1;Clavier;abc\n")

    def test_prix_negatif(self) -> None:
        with self.assertRaises(PrixNegatifException):
            self.charger_texte("A1;Clavier;-2\n")


if __name__ == "__main__":
    unittest.main()
