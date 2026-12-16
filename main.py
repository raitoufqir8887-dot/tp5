"""Point d'entrée : python main.py [fichier.csv]"""
import logging
import sys

from csv_reader import CsvException, charger_csv


def main():
    logging.basicConfig(filename="erreurs.log", encoding="utf-8",
                        format="%(asctime)s %(levelname)s %(message)s")
    chemin = sys.argv[1] if len(sys.argv) > 1 else "articles.csv"
    try:
        articles = charger_csv(chemin)
    except CsvException as e:  # couvre toutes les erreurs d'import
        logging.error("%s : %s", type(e).__name__, e)
        print(f"Import impossible. {e}")
        return 1
    print(f"{len(articles)} article(s) importé(s) :")
    for a in articles:
        print(f"  {a['id']} - {a['nom']} : {a['prix']:.2f} €")
    return 0


if __name__ == "__main__":
    sys.exit(main())
