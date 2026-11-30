# Jeu du nombre secret : Révision de ma faculté algorithimque 

Petit jeu en console écrit en Python : l'ordinateur tire un nombre au hasard, et tu dois le deviner en un nombre limité d'essais. À chaque proposition, le programme indique si ton nombre est trop petit ou trop grand.
Et avec des scores adaptés.


## Outils

- Python (3.6 ou plus récent)
- Aucune dépendance externe (uniquement les bibliothèques  : `random`,`datetime`)


## Lancement le jeu

```bash
python jeu_nombre_secret.py

```

## Règles

1. Choisis un niveau de difficulté (1, 2 ou 3).
2. Le programme tire un nombre secret dans la plage du niveau (bornes incluses).
3. Propose un nombre : le programme répond « Trop petit » ou « Trop grand ».
4. Tu gagnes si tu trouves le nombre avant d'épuiser tes essais, sinon le nombre secret est révélé.
5. Plus ton score est petit , plus tu es un bon joeur
6. Calcul du score:

        if  nbr_essai < max_essai / 2:
            alpha = 9
        elif max_essai / 2 <= nbr_essai < max_essai * (3 / 4):
            alpha = 16
        else:
            alpha = 30

        L'objectif de alpha est est de pénaliser le score en fonction du niveau et du nombre d'essaie.
        Donc alpha plus grand si niveau facile ou nombre essaies élevés

        if a == -20 and b == 120: ---->   niveau difficle : on lui favorise un bon score 
            alpha -= 3
        if a == 1 and b == 100:  ---->   niveau moyen : on lui favorise un bon score  relativement 
            alpha -= 0.5

        score = round((nbr_essai * alpha) / 100, 2)  ---->   formule implémentée pour le score 

Une saisie invalide (texte, champ vide) est refusée et **ne consomme pas d'essai**.

## Niveaux

| Niveau        | Plage     | Essais |
|---------------|-----------|--------|
| 1 - Facile    | 1  à    70|    12  |
| 2 - Moyen     | 1  à   100|     8  |
| 3 - Difficile |-20 à   120|     5  |


> Avec une recherche dichotomique parfaite, `n` essais permettent de couvrir au plus `2^n - 1` valeurs. Le niveau difficile (5 essais, 141 valeurs possibles) est donc très exigeant : la chance semble  y joué  un grand rôle donc .

## Exemple de partie

```text
 nom : 1
INFO:
1 - Facile
2 - Moyen
3 - Difficile
Choisissez le numéro correspondant pour jouer !
zzz
Entrée invalide : tapez 1, 2 ou 3.
INFO:
1 - Facile
2 - Moyen
3 - Difficile
Choisissez le numéro correspondant pour jouer !
1
Le nombre secret est compris entre 1 et 70. Vous avez 12 essais.
Plus votre score est petit plus vous en avez un meilleur!
Entrez un nombre pour deviner le nombre secret : jjj
Vous devez entrer un entier.
Entrez un nombre pour deviner le nombre secret : 23
Trop grand. Essais restants : 11
Entrez un nombre pour deviner le nombre secret : 16
Trop petit. Essais restants : 10
Entrez un nombre pour deviner le nombre secret : 19
Bravo ! Trouvé en 3 essai(s).
Score de la partie : 3.0
```

## Structure du code

| Fonction             | Rôle |
|---                           |---|
| ` utilitaires.py`    | Module contenant : `convertir_en_entier(texte)`Convertit une saisie en entier, renvoie `None` si impossible ;`ouvrir_fichier(nom_fichier="historique.csv", mode="r")` qui teste bein l'ouvertuere des fichiers |
| `logic.py`           | utilise `generer_nombre()` , `demander_nombre()` ,`verifier_proposition() ` nécessaires pour le déroulement du jeu |
| `generer_nombre(a, b)`| Tire le nombre secret avec `random.randint` (bornes incluses) |
| `history.py`         |contient `historique(nom_joueur, nouveau_score, nbr_essai, nom_fichier="historique.csv") `responsable de la création d'un fichier d'historique|
| `verifier_proposition(secret, proposition)` | Renvoie `-1` (trop petit), `1` (trop grand) ou `0` (trouvé) |
| ` game.py`                                  | responsble du jeu : met toute la logique du jeu dans `jouer_partie(a, b, max_essai)` |
| `main.py`                              | fichier du programme principal (utilise pour tester aussi ici) |

> Ce qui est particulièrement intérressant avec `history.py` et sa fameuse fonction est qu'elle teste d'abord si le joueur existe dans le fichier avant de l'ajouter, ce qui permet de n'avoir qu'une ligne dans la base,laquelle est ici de type csv.



## Pistes d'amélioration

-  Option «Rejouer ?» +  Interface graphique
-  Mode «l'ordinateur devine» (recherche dichotomique)

-proposit

## quelques limites prioritaires
- l'historique n'enrégitre pas le niveau choisit(important pour comparer les joueurs)
- l'historique actuel ne fait que le cummulé des scores,déséquilibres de comparaisons( réflexion déja engagée dessus)

## Licence

Distribué sous licence MIT. Voir le fichier `LICENSE`.

