import unittest

from compte import CompteBancaire, MontantInvalideException, SoldeInsuffisantException


class TestCompteBancaire(unittest.TestCase):
    def setUp(self) -> None:
        self.compte = CompteBancaire("Alice", 100)

    def test_depot_augmente_le_solde(self) -> None:
        self.compte.deposer(25)
        self.assertEqual(self.compte.solde, 125)

    def test_retrait_valide_diminue_le_solde(self) -> None:
        self.compte.retirer(40)
        self.assertEqual(self.compte.solde, 60)

    def test_retrait_superieur_au_solde_est_refuse_sans_modifier_le_solde(self) -> None:
        with self.assertRaises(SoldeInsuffisantException):
            self.compte.retirer(101)
        self.assertEqual(self.compte.solde, 100)

    def test_montants_non_positifs_sont_refuses(self) -> None:
        for montant in (0, -1):
            with self.subTest(montant=montant), self.assertRaises(MontantInvalideException):
                self.compte.deposer(montant)

    def test_affichage(self) -> None:
        self.assertEqual(self.compte.afficher(), "Compte: Alice, Solde: 100€")


if __name__ == "__main__":
    unittest.main()
