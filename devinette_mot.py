## Utf-8 MalFenalne lon -- nv
# -- le progaramme est aussi une modélisation du monde. Fen

import random
import csv

def ouvrir_fichier(nom_fichier="historique.csv", mode="r"):
    try:
        return open(nom_fichier, mode, encoding="utf-8")
    except FileNotFoundError:
        # Crée le fichier puis l'ouvre dans le mode demandé
        open(nom_fichier, "w", encoding="utf-8").close()
        return open(nom_fichier, mode, encoding="utf-8")


def identite_joueur():
    nom = input(" nom : ").strip()
    score = 0
    return nom,score


def historique(nom_joueur, nouveau_score, nbr_essai, nom_fichier="historique.csv"):
    lignes = []
    joueur_trouve = False
    #  Ouverture en lecture avec notre  fonction ouvreuse de fic
    history = ouvrir_fichier(nom_fichier, mode="r")
    lecteur = csv.reader(history)
    for ligne in lecteur:
        if ligne and ligne[0].lower() == nom_joueur.lower():
            joueur_trouve = True
            ancien_score = float(ligne[1])
            if nouveau_score < ancien_score:
                print(f"Nouveau record personnel pour {nom_joueur} ! ({ancien_score} -> {nouveau_score})")
                ligne[1] = str(nouveau_score)
                ligne[2] = str(nbr_essai)
            else:  # petit rappel plus nos scores sont petit plus nous sommes gagnons  hein !
                print(f"Score actuel ({nouveau_score}) moins bon que le record ({ancien_score}). Record conservé.")
        lignes.append(ligne)
    history.close()  # Obligatoire avant de rouvrir en écriture

    # Ajout si  c'est un nouveau joueur
    if not joueur_trouve:
        print(f"Nouveau joueur enregistré : {nom_joueur}")
        lignes.append([nom_joueur, str(nouveau_score), str(nbr_essai)])

    # Ouverture en écriture avec la fonction pour mettre ses scores 
    history = ouvrir_fichier(nom_fichier, mode="w")
    ecrivain = csv.writer(history)
    ecrivain.writerows(lignes) # 
    history.close()  # Obligatoire pour valider l'écriture sur le disque



def convertir_en_entier(texte):
    """Retourne l'entier correspondant à string, ou None si impossible."""
    try:
        return int(texte)
    except ValueError:
        return None


def choisir_niveau():
    """Boucle jusqu'à un choix valide -- retourne (a, b, max_essai)."""
    parametres = {
        1: (1, 70, 12),
        2: (1, 100, 8),
        3: (-20, 120, 8)}
    while True:
        saisie = input(
            "INFO:\n1 - Facile\n2 - Moyen\n3 - Difficile\n"
            "Choisissez le numéro correspondant pour jouer !\n")
        niveau = convertir_en_entier(saisie)
        if niveau in parametres.keys():     # TANT QUE PAS ça ON CONTINUE
            return parametres[niveau]  # il devient un tubple compris de tuple 
        print("Entrée invalide : tapez 1, 2 ou 3.")


def generer_nombre(a=0, b=100):
    return random.randint(a, b)       


def demander_nombre():
    """Boucle jusqu'à obtenir un entier valide."""
    while True:
        nombre = convertir_en_entier(input("Entrez un nombre pour deviner le nombre secret : "))
        if nombre is not None:
            return nombre
        print("Vous devez entrer un entier.")




def verifier_proposition(nombre_secret, nombre_propose):
    """-1 si trop petit, 1 si trop grand, 0 si trouvé."""
    if nombre_propose < nombre_secret:
        return -1
    if nombre_propose > nombre_secret:
        return 1
    return 0        # si pas ces 2 cas , alors forcément cas d'égalité donc!


def jouer_partie(a, b, max_essai):
    """ toute la logique du jeu """
    nombre_secret = generer_nombre(a, b)  
    print(f"Le nombre secret est compris entre {a} et {b}. "
          f"Vous avez {max_essai} essais.\nPlus votre score est petit plus vous en avez un meilleur!")
    
    nbr_essai = max_essai  # Valeur par défaut en cas de défaite
    for essai in range(1, max_essai + 1):
        proposition = demander_nombre()
        resultat = verifier_proposition(nombre_secret, proposition)

        if resultat == 0:
            print(f"Bravo ! Trouvé en {essai} essai(s).")
            break

        indice = "Trop petit" if resultat == -1 else "Trop grand"    # mon fameux opérateur ternaire !
        print(f"{indice}. Essais restants : {max_essai - essai}")
        nbr_essai = max_essai - essai
    else:  # aucun break : tous les essais sont épuisés logiquement donc !
        print(f"Perdu ! Le nombre secret était : {nombre_secret}")

    if nbr_essai < max_essai / 2:
        alpha = 9
    elif max_essai / 2 <= nbr_essai < max_essai * (3 / 4):
        alpha = 16
    else:
        alpha = 30

    if a == -20 and b == 120:
        alpha -= 3
    if a == 1 and b == 100:
        alpha -= 0.5

    score = round((nbr_essai * alpha) / 100, 2)
    print(f"Score de la partie : {score}")
    return score, nbr_essai



# PROGRAMME PRINCIPAL
if __name__ == "__main__":
    identite_joueur()
    a, b, max_essai = choisir_niveau() # il etait un tubple compris de tuple 
    jouer_partie(a, b, max_essai)
    ouvrir_fichier()



