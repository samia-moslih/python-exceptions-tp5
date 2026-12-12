import logging


class ReservationException(Exception):
    """Classe de base pour les erreurs de réservation."""


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


class Evenement:
    def __init__(self, nom: str, capacite: int) -> None:
        if not nom.strip():
            raise ValueError("Le nom de l’événement ne peut pas être vide.")
        if not isinstance(capacite, int) or isinstance(capacite, bool) or capacite <= 0:
            raise ValueError("La capacité doit être un entier positif.")
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        self._logger = logging.getLogger(__name__)

    def reserver(self, nom_client: str, nb_places: int) -> None:
        try:
            if not isinstance(nom_client, str) or not nom_client.strip():
                raise NomClientInvalideException("Nom du client requis.")
            if not isinstance(nb_places, int) or isinstance(nb_places, bool) or nb_places <= 0:
                raise NombreInvalideException("Le nombre de places doit être un entier positif.")
            if self.places_reservees + nb_places > self.capacite:
                raise CapaciteDepasseeException("Capacité dépassée.")

            self.places_reservees += nb_places
            self._logger.info(
                "Réservation confirmée : client=%s, places=%s, événement=%s",
                nom_client,
                nb_places,
                self.nom,
            )
        except ReservationException as erreur:
            self._logger.warning(
                "Réservation refusée : client=%s, places=%s, événement=%s, erreur=%s",
                nom_client,
                nb_places,
                self.nom,
                erreur,
            )
            raise

    def afficher(self) -> str:
        return (
            f"Événement: {self.nom} — "
            f"{self.places_reservees}/{self.capacite} places réservées"
        )
