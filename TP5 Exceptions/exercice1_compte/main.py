from compte import (
    CompteBancaire,
    MontantInvalideException,
    SoldeInsuffisantException,
)


if __name__ == "__main__":
    compte = CompteBancaire("Alice", 100)
    print(compte.afficher())
    try:
        compte.retirer(150)
    except SoldeInsuffisantException as erreur:
        print("Erreur:", erreur)

    compte.deposer(25)
    print(compte.afficher())
    try:
        compte.deposer(-5)
    except MontantInvalideException as erreur:
        print("Erreur:", erreur)
