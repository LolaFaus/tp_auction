"""
Script d'échauffement pour le TP sur les enchères.

Ce script vous permet de pratiquer deux concepts essentiels :
1. L'HÉRITAGE en programmation orientée objet
2. Les TESTS UNITAIRES et les MOCKS (objets de test)

À COMPLÉTER : Recherchez les sections marquées avec "TODO" et complétez le code en suivant le tp.
"""

import unittest


# =============================================================================
# ÉCHAUFFEMENT 1 : L'HÉRITAGE
# =============================================================================

"""
=== CONCEPT D'HÉRITAGE ===

L'héritage permet à une classe (classe fille) de réutiliser le code d'une autre classe (classe mère).
C'est un mécanisme fondamental de la programmation orientée objet.

Points clés :
- class Fille(Mere): déclare que Fille hérite de Mere
- La classe fille hérite de TOUTES les méthodes et attributs de la classe mère
- La classe fille peut SURCHARGER (redéfinir) une méthode de la classe mère
- super() permet d'appeler la version de la classe mère (rarement utilisé)
- self.methode() cherche d'abord dans la classe réelle de l'objet, puis dans les parents
"""

class Animal:
    """
    Classe de base pour les animaux.
    C'est la classe MERE.

    Remarquez que describe() APPELLE self.sound().
    Quand on appellera describe() sur un Dog, self sera un Dog,
    donc self.sound() trouvera la version de Dog !
    """

    def __init__(self, name):
        self.name = name

    def sound(self):
        """
        Méthode qui retourne le son de l'animal.
        Dans la classe de base, on retourne "..." par défaut.
        """
        return "..."

    def describe(self):
        """
        Méthode qui décrit l'animal.
        Elle utilise self.sound() pour obtenir le son spécifique.
        C'est la MÉTHODE PATRON (template method) : le squelette est écrit ici,
        mais le comportement spécifique est délégué aux classes filles.
        """
        return f"{self.name} says {self.sound()}"


class Dog(Animal):
    """
    Classe fille d'Animal.
    Hérite de tout le code d'Animal (init, describe).
    On redéfinit UNIQUEMENT sound(); describe() est héritée.
    """

    def sound(self):
        return "Woof"


class Cat(Animal):
    """Classe fille d'Animal, qui fait "Meow"."""

    def sound(self):
        return "Meow"


class Bird(Animal):
    """
    Classe fille d'Animal, avec un paramètre supplémentaire can_fly.
    """

    def __init__(self, name, can_fly=True):
        # le parent initialise name, puis on range ce qui nous est propre
        super().__init__(name)
        self.can_fly = can_fly

    def sound(self):
        return "Tweet"

    def describe(self):
        # on COMPLÈTE la version du parent au lieu de la réécrire
        text = super().describe()
        if self.can_fly:
            text += " and flies"
        return text


# pour tester

try:
    assert Bird("Tweety").describe() == "Tweety says Tweet and flies"
    assert Bird("Pingu", can_fly=False).describe() == "Pingu says Tweet"
    assert Bird("Tweety").name == "Tweety"
except Exception as e:
    print("OOPS - Something's wrong")
    print(f"Error message : {e}")
else:
    print('Congrats ! Your implementation works !')


# =============================================================================
# ÉCHAUFFEMENT 2 : LES TESTS UNITAIRES ET LES MOCKS
# =============================================================================


class TestAnimals(unittest.TestCase):
    """Tests des animaux (l'attendu en premier, comme demandé)."""

    def test_dog(self):
        self.assertEqual("Rex says Woof", Dog("Rex").describe())

    def test_bird_no_fly(self):
        self.assertEqual("Pingu says Tweet",
                         Bird("Pingu", can_fly=False).describe())

    def test_bird_flies(self):
        self.assertEqual("Tweety says Tweet and flies",
                         Bird("Tweety").describe())

    def test_dog_needs_name(self):
        with self.assertRaises(TypeError):
            Dog()  # pylint: disable=no-value-for-parameter


# échauffement 2.2 : un faux objet pour remplacer input et print

class Greeter:
    """Interagit avec l'utilisateur uniquement via self.cli."""

    def __init__(self, cli):
        self.cli = cli

    def play(self):
        name = self.cli.prompt("What is your name?")
        self.cli.display(f"Hello {name}!")


class ScriptedCli:
    """MOCK : un faux CLI qui rejoue des réponses écrites à l'avance."""

    def __init__(self, answers):
        # on COPIE la liste : pop() ne doit pas vider celle de l'appelant
        self.answers = list(answers)
        self.displayed = []

    def display(self, message):
        self.displayed.append(message)

    def prompt(self, message):
        # l'utilisateur voit la question, donc on l'enregistre aussi
        self.displayed.append(message)
        return self.answers.pop(0)


# =============================================================================
# TESTS AUTOMATIQUES (ne pas modifier)
# =============================================================================

def test_inheritance():
    """Teste les classes d'héritage une fois complétées."""
    print("\n=== Test de l'héritage ===")

    try:
        # Test Dog
        assert Dog("Rex").describe() == "Rex says Woof"
        print("[OK] Dog: Rex says Woof")

        # Test Cat
        assert Cat("Tom").describe() == "Tom says Meow"
        print("[OK] Cat: Tom says Meow")

        # Test Animal
        assert Animal("Ghost").describe() == "Ghost says ..."
        print("[OK] Animal: Ghost says ...")

        # Test isinstance et issubclass
        assert isinstance(Dog("Rex"), Animal)
        assert issubclass(Cat, Animal)
        print("[OK] Dog est bien un Animal")
        print("[OK] Cat est bien une sous-classe d'Animal")

        # Vérifier que describe n'est pas réécrite dans Dog
        assert "describe" not in vars(Dog), "describe must be inherited, not rewritten"
        print("[OK] describe est bien héritée de Animal")

        # Test Bird qui vole
        assert Bird("Tweety").describe() == "Tweety says Tweet and flies"
        print("[OK] Bird (volant): Tweety says Tweet and flies")

        # Test Bird qui ne vole pas
        assert Bird("Pingu", can_fly=False).describe() == "Pingu says Tweet"
        print("[OK] Bird (non-volant): Pingu says Tweet")

        # Test MRO (Method Resolution Order)
        print(f"[OK] Dog.__mro__ = {Dog.__mro__}")

        print("\n=== Tous les tests d'héritage réussis ! ===\n")
        return True
    except Exception as e:
        print(f"\n[ERREUR] Test d'héritage échoué : {e}\n")
        return False


def test_scripted_cli():
    """Teste la classe ScriptedCli une fois complétée."""
    print("=== Test de ScriptedCli ===")

    try:
        cli = ScriptedCli(["Ada"])
        Greeter(cli).play()

        expected = ["What is your name?", "Hello Ada!"]
        assert cli.displayed == expected, f"Expected {expected}, got {cli.displayed}"
        print(f"[OK] Messages affichés: {cli.displayed}")

        print("\n=== Tous les tests ScriptedCli réussis ! ===\n")
        return True
    except Exception as e:
        print(f"\n[ERREUR] Test ScriptedCli échoué : {e}\n")
        return False


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print(" ÉCHAUFFEMENT TP ENCHÈRES")
    print("="*60)
    print("\nComplétez les sections marquées avec TODO")
    print("Puis relancez ce script pour vérifier votre travail.\n")

    # Exécuter les tests d'héritage
    inheritance_ok = test_inheritance()

    # Exécuter les tests unitaires avec unittest
    print("=== Exécution des tests unitaires (unittest) ===")
    try:
        unittest.main(argv=["ignored"], exit=False, verbosity=2)
        unittest_ok = True
    except:
        unittest_ok = False

    # Exécuter les tests ScriptedCli
    cli_ok = test_scripted_cli()

    print("\n" + "="*60)
    if inheritance_ok and unittest_ok and cli_ok:
        print(" BRAVO ! ÉCHAUFFEMENT TERMINÉ AVEC SUCCÈS !")
    else:
        print(" Certains tests échouent. Continuez à compléter le code !")
    print("="*60 + "\n")
