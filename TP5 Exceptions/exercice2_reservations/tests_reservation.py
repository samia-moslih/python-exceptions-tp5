import unittest

from reservation import (
    CapaciteDepasseeException,
    Evenement,
    NomClientInvalideException,
    NombreInvalideException,
)


class TestEvenement(unittest.TestCase):
    def setUp(self) -> None:
        self.evenement = Evenement("Concert", 5)

    def test_reservation_valide_met_a_jour_le_compteur(self) -> None:
        self.evenement.reserver("Yassir", 3)
        self.assertEqual(self.evenement.places_reservees, 3)

    def test_nom_vide_est_refuse_sans_reserver(self) -> None:
        with self.assertRaises(NomClientInvalideException):
            self.evenement.reserver("  ", 1)
        self.assertEqual(self.evenement.places_reservees, 0)

    def test_nombre_invalide_est_refuse(self) -> None:
        for nombre in (0, -1, 1.5):
            with self.subTest(nombre=nombre), self.assertRaises(NombreInvalideException):
                self.evenement.reserver("Nadia", nombre)

    def test_capacite_depassee_est_refusee_sans_changer_le_compteur(self) -> None:
        self.evenement.reserver("Yassir", 4)
        with self.assertRaises(CapaciteDepasseeException):
            self.evenement.reserver("Nadia", 2)
        self.assertEqual(self.evenement.places_reservees, 4)

    def test_afficher(self) -> None:
        self.evenement.reserver("Yassir", 2)
        self.assertEqual(self.evenement.afficher(), "Événement: Concert — 2/5 places réservées")


if __name__ == "__main__":
    unittest.main()
