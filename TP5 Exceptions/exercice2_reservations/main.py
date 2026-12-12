import logging

from reservation import Evenement, ReservationException


if __name__ == "__main__":
    logging.basicConfig(
        filename="reservations.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        encoding="utf-8",
    )

    evenement = Evenement("Concert", 5)
    demandes = [("Yassir", 3), ("", 1), ("Nadia", 4)]

    for nom_client, nombre in demandes:
        try:
            evenement.reserver(nom_client, nombre)
            print(f"Réservation confirmée pour {nom_client} ({nombre} places).")
        except ReservationException as erreur:
            print("Erreur:", erreur)

    print(evenement.afficher())
    print("Les tentatives ont été consignées dans reservations.log")
