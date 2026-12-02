import datetime as dt


def compte_a_rebours():
    """Fonction qui va évaluer la durée de chaque session."""
    pass


def convertir_en_entier(texte):
    """Retourne l'entier correspondant à texte, ou None si impossible.
    On vérifie bien les entrées."""
    try:
        return int(texte)
    except ValueError:
        return None


def ouvrir_fichier(nom_fichier="historique.csv", mode="r"):
    """Ouvre sans souci les fichiers (les crée s'ils n'existent pas)."""
    try:
        return open(nom_fichier, mode, newline="", encoding="utf-8")
    except FileNotFoundError:
        # Crée le fichier puis l'ouvre dans le mode demandé
        open(nom_fichier, "w", newline="", encoding="utf-8").close()
        return open(nom_fichier, mode, newline="", encoding="utf-8")