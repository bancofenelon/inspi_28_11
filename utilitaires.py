




def convertir_en_entier(texte):
    """Retourne l'entier correspondant à string, ou None si impossible.
       on verifie bien les entrées """
    try:
        return int(texte)
    except ValueError:
        return None


def ouvrir_fichier(nom_fichier="historique.csv", mode="r"):
    """ouvrir sans soucis les fichiers """
    try:
        return open(nom_fichier, mode, encoding="utf-8")
    except FileNotFoundError:
        # Crée le fichier puis l'ouvre dans le mode demandé
        open(nom_fichier, "w", encoding="utf-8").close()
        return open(nom_fichier, mode, encoding="utf-8")
