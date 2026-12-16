"""Exercice 2 : système de réservation (avec extensions)."""
import logging
from collections import deque
from itertools import count

logger = logging.getLogger("reservation")


class ReservationException(Exception):
    pass


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        self.reservations = {}        # identifiant -> (nom, places)
        self.file_attente = deque()   # (nom, places)
        self._identifiants = count(1)

    def reserver(self, nom_client, nb_places, attendre=False):
        """Retourne l'identifiant de réservation, ou None si mis en file d'attente."""
        logger.info("Tentative : client=%r places=%r", nom_client, nb_places)
        try:
            if not nom_client.strip():
                raise NomClientInvalideException("Nom du client requis.")
            if nb_places <= 0:
                raise NombreInvalideException("Nombre de places invalide.")
            # Une demande plus grande que la salle ne pourra jamais être servie
            if nb_places > self.capacite:
                raise CapaciteDepasseeException("Capacité dépassée.")
            if self.places_reservees + nb_places > self.capacite:
                if not attendre:
                    raise CapaciteDepasseeException("Capacité dépassée.")
                self.file_attente.append((nom_client, nb_places))
                logger.info("Mis en file d'attente : %s", nom_client)
                print(f"{nom_client} est en file d'attente ({nb_places} places).")
                return None
        except ReservationException as e:
            logger.warning("Refusée : %s", e)
            raise
        return self._confirmer(nom_client, nb_places)

    def _confirmer(self, nom_client, nb_places):
        identifiant = next(self._identifiants)
        self.reservations[identifiant] = (nom_client, nb_places)
        self.places_reservees += nb_places
        logger.info("Confirmée n°%s : %s (%s places)", identifiant, nom_client, nb_places)
        print(f"Réservation confirmée pour {nom_client} ({nb_places} places).")
        return identifiant

    def annuler(self, identifiant):
        if identifiant not in self.reservations:
            raise ReservationException("Réservation introuvable.")
        _, nb_places = self.reservations.pop(identifiant)
        self.places_reservees -= nb_places
        logger.info("Annulation n°%s", identifiant)
        # On sert la file dans l'ordre d'arrivée
        while self.file_attente and self.places_reservees + self.file_attente[0][1] <= self.capacite:
            self._confirmer(*self.file_attente.popleft())

    def afficher(self):
        print(f"Événement: {self.nom} — {self.places_reservees}/{self.capacite} places réservées")


if __name__ == "__main__":
    logging.basicConfig(filename="reservations.log", encoding="utf-8", level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s")
    event = Evenement("Concert", 5)
    try:
        event.reserver("", 2)
    except ReservationException as e:
        print("Erreur:", e)

    print("\n--- Extensions ---")
    premiere = event.reserver("Sara", 4)
    event.reserver("Ali", 3, attendre=True)
    event.annuler(premiere)
    event.afficher()
