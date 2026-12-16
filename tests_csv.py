import os
import tempfile
import unittest

from csv_reader import (FichierIntrouvableException, LigneInvalideException,
                        PrixNegatifException, charger_csv)


class TestCsv(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)

    def creer(self, contenu):
        chemin = os.path.join(self.dossier.name, "test.csv")
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(contenu)
        return chemin

    def test_trois_articles_et_lignes_vides(self):
        articles = charger_csv(self.creer("1;A;10\n\n2;B;2.5\n3;C;3\n"))
        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[1], {"id": "2", "nom": "B", "prix": 2.5})

    def test_entete_ignoree(self):
        self.assertEqual(len(charger_csv(self.creer("id;nom;prix\n1;A;10\n"))), 1)

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv(os.path.join(self.dossier.name, "absent.csv"))

    def test_lignes_invalides(self):
        for contenu in ("1;A;abc\n", "1;A\n", "1;A;2;3\n", "1;;2\n", "1;A;nan\n"):
            with self.subTest(contenu=contenu), self.assertRaises(LigneInvalideException):
                charger_csv(self.creer(contenu))

    def test_prix_negatif_ou_nul(self):
        for contenu in ("1;A;-5\n", "1;A;0\n"):
            with self.subTest(contenu=contenu), self.assertRaises(PrixNegatifException):
                charger_csv(self.creer(contenu))


if __name__ == "__main__":
    unittest.main()
