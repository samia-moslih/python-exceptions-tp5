class TransactionException(Exception):
    """Classe de base pour les erreurs d’opération bancaire."""


class SoldeInsuffisantException(TransactionException):
    """Le compte ne dispose pas du solde nécessaire au retrait."""


class MontantInvalideException(TransactionException):
    """Le montant d’une opération doit être strictement positif."""


class CompteBancaire:
    def __init__(self, nom: str, solde: float = 0.0) -> None:
        if not nom.strip():
            raise ValueError("Le nom du titulaire ne peut pas être vide.")
        if not isinstance(solde, (int, float)) or isinstance(solde, bool):
            raise TypeError("Le solde initial doit être un nombre.")
        if solde < 0:
            raise ValueError("Le solde initial ne peut pas être négatif.")
        self.nom = nom
        self.solde = float(solde)

    @staticmethod
    def _valider_montant(montant: float) -> float:
        if not isinstance(montant, (int, float)) or isinstance(montant, bool):
            raise MontantInvalideException("Le montant doit être un nombre positif.")
        if montant <= 0:
            raise MontantInvalideException("Le montant doit être strictement positif.")
        return float(montant)

    def deposer(self, montant: float) -> None:
        montant = self._valider_montant(montant)
        self.solde += montant

    def retirer(self, montant: float) -> None:
        montant = self._valider_montant(montant)
        if montant > self.solde:
            raise SoldeInsuffisantException("Solde insuffisant pour ce retrait.")
        self.solde -= montant

    def afficher(self) -> str:
        return f"Compte: {self.nom}, Solde: {self.solde:g}€"
