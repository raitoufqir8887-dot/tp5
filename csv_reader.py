"""Exercice 3 : import CSV sécurisé (id;nom;prix)."""
import csv
import math


class CsvException(Exception):
    """Base des erreurs d'import."""


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    """Prix négatif ou nul."""


def _valider_ligne(champs, numero):
    if len(champs) != 3:
        raise LigneInvalideException(f"Ligne {numero} : 3 colonnes attendues, {len(champs)} trouvée(s).")
    identifiant, nom, texte_prix = (c.strip() for c in champs)
    if not identifiant or not nom:
        raise LigneInvalideException(f"Ligne {numero} : id ou nom vide.")
    try:
        prix = float(texte_prix)
    except ValueError as e:
        raise LigneInvalideException(f"Ligne {numero} : prix non numérique ({texte_prix!r}).") from e
    if not math.isfinite(prix):
        raise LigneInvalideException(f"Ligne {numero} : prix non numérique ({texte_prix!r}).")
    if prix <= 0:
        raise PrixNegatifException(f"Ligne {numero} : le prix doit être > 0 ({texte_prix}).")
    return {"id": identifiant, "nom": nom, "prix": prix}


def charger_csv(chemin):
    """Retourne la liste des articles, ou lève une CsvException."""
    articles = []
    premiere = True
    try:
        with open(chemin, encoding="utf-8-sig", newline="") as fichier:
            lecteur = csv.reader(fichier, delimiter=";")
            for champs in lecteur:
                if not any(c.strip() for c in champs):
                    continue  # ligne vide
                entete = premiere and [c.strip().lower() for c in champs] == ["id", "nom", "prix"]
                premiere = False
                if not entete:
                    articles.append(_valider_ligne(champs, lecteur.line_num))
    except FileNotFoundError as e:
        raise FichierIntrouvableException(f"Fichier introuvable : {chemin}") from e
    except (OSError, UnicodeDecodeError, csv.Error) as e:
        raise CsvException(f"Lecture impossible de {chemin} : {e}") from e
    return articles
