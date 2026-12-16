"""Exercice 1 : exceptions personnalisées (avec extensions)."""
import logging

logger = logging.getLogger("banque")


class TransactionException(Exception):
    """Base des erreurs financières."""


class SoldeInsuffisantException(TransactionException):
    pass


class MontantNegatifException(TransactionException):
    """Montant nul ou négatif."""


class CompteBancaire:
    def __init__(self, nom, solde=0):
        self.nom = nom
        self.solde = solde

    def _verifier_montant(self, montant):
        if montant <= 0:
            raise MontantNegatifException("Le montant doit être strictement positif.")

    def deposer(self, montant):
        self._verifier_montant(montant)
        self.solde += montant

    def retirer(self, montant):
        # Sans ce contrôle, retirer(-50) augmenterait le solde
        self._verifier_montant(montant)
        if montant > self.solde:
            raise SoldeInsuffisantException("Solde insuffisant pour ce retrait.")
        self.solde -= montant

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde}€")


if __name__ == "__main__":
    logging.basicConfig(filename="banque.log", encoding="utf-8",
                        format="%(asctime)s %(levelname)s %(message)s")
    compte = CompteBancaire("Alice", 100)
    compte.afficher()
    for operation, montant in [(compte.retirer, 150), (compte.deposer, -20)]:
        try:
            operation(montant)
        except TransactionException as e:
            logger.error("%s (montant : %s)", e, montant)
            print("Erreur:", e)
