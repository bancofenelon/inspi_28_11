# Jeu du nombre secret : Un peu  d'algorithmique!s

Petit jeu en console écrit en Python : l'ordinateur tire un nombre au hasard, et tu dois le deviner en un nombre limité d'essais. À chaque proposition, le programme indique si ton nombre est trop petit ou trop grand. Un score tient compte du nombre d'essais utilisés **et** de la difficulté du niveau choisi.

## Outils

- Python + IDE
- Aucune dépendance externe (uniquement les bibliothèques standards : `random`, `datetime`, `math`, `csv`)

## Lancement 

```bash
git clone https://github.com/bancofenelon/inspi_28_11.git/
cd inspi_28_11
python main.py
```

## Règles

1. Choisis un niveau de difficulté (1, 2 ou 3).
2. Le programme tire un nombre secret dans la plage du niveau (bornes incluses).
3. Propose un nombre : le programme répond « Trop petit » ou « Trop grand ».
4. Tu gagnes si tu trouves le nombre avant d'épuiser tes essais, sinon le nombre secret est révélé.
5. Une saisie invalide (texte, champ vide) est refusée et **ne consomme pas d'essai**.
6. **Plus ton score est petit, meilleur tu es.**

## Niveaux

| Niveau        | Plage      | Valeurs | Essais optimum | Essais donnés | Marge |
|---------------|------------|---------|----------------|---------------|-------|
| 1 - Facile    | 1 à 70     | 70      | 7              | 10            | 3     |
| 2 - Moyen     | 1 à 100    | 100     | 7              | 8             | 1     |
| 3 - Difficile | -20 à 120  | 141     | 8              | 8             | 0     |

> **Essais optimum** : avec une recherche dichotomique parfaite (couper l'intervalle en deux à chaque essai), `N` valeurs demandent `⌈log2(N)⌉` essais au plus. La **marge** est la différence entre les essais donnés et cet optimum.
> Au niveau difficile, la marge est nulle : il faut jouer la dichotomie parfaite, sans aucune erreur. Ce niveau est un jeu de méthode, pas de chance.
**info** :En effet , la formule optimum = log_2(N) représente le nombre minimal d'étapes (ou de bits) dans le pire des cas pour distinguer $N$ possibilités à l'aide de décisions binaires

## Calcul du score

L'objectif est de faire un score dépendant du nombre d'éssais 
et du niveau choisi.N'oublions pas que dans notre cas ici, plus le score est faible , plus il est meilleur et donc entre guillemet, "plus il évolue!".

```
optimum = ceil(log2(N))                        N = b - a + 1 (nombre de valeurs possibles)
score   = nbr_essai × max_essai / optimum² -1    (arrondi à 2 décimales)
```

La formule combine deux facteurs :

- **`nbr_essai / optimum`** : comparaison avec la stratégie parfaite. Une valeur de 1.0 signifie « aussi efficace que la dichotomie ».
- **`max_essai / optimum`** : mesure de la marge du niveau. Plus le niveau est serré (peu d'essais en plus de l'optimum), plus ce facteur est petit, donc plus le score est bon.

- ** -1 **: pour la logique de faible équivaut à bon puisque tous ce qui ratent ont jusque là un score nul .


**Conséquences :**

- moins d'essais utilisés donne un meilleur score (plus petit) ;
- à nombre d'essais égal, un niveau plus difficile donne un meilleur score.
- **Attention! :** `0` est la norme pour le jeu.Donc plus votre score se rapproche de zéro plus il est un bon score au fait.(c'est toute la logique du **-1**)

| Essais utilisés | Facile | Moyen | Difficile |
|-----------------|--------|-------|-----------|
| 4               | 0.82   | 0.65  | 0.50      |
| 6               | 1.22   | 0.98  | 0.75      |
| 8               | 1.63   | 1.31  | 1.00      |

Le score est calculé à partir de `a`, `b` et `max_essai` uniquement : la formule est la même 
pour tous les niveaux.

```python
def calculer_score(nbr_essai, a, b, max_essai):
    """Plus le score est petit, meilleur il est. Négatif = très bon."""
    optimum = math.ceil(math.log2(b - a + 1))
    return round(nbr_essai * max_essai / optimum ** 2  - 1, 2)
```
Donc -0.02 est toléré à -0.18 (pour un même niveau si vous voulez).

**Attention! :** la palge des valeurs pour le score ici est de -1 à  2 environ
- -1 est le score maximal donc si vous épuisez tous les éssais quelque soit le niveau
- 0 est le meilleur score pour le niveau difficle
-  0.31 est celui du niveau intermédiaire
-  1.94 est celui du niveau facile 


## Exemple de partie

```text
 pseudo : tom2
INFO:
1 - Facile
2 - Moyen
3 - Difficile
Choisissez le numéro correspondant pour jouer !
2
Le nombre secret est compris entre 1 et 100. Vous avez 8 essais.
Plus votre score est petit plus vous en avez un meilleur!
Entrez un nombre pour deviner le nombre secret : 50
Trop petit. Essais restants : 7
Entrez un nombre pour deviner le nombre secret : 75
Trop petit. Essais restants : 6
Entrez un nombre pour deviner le nombre secret : 83
Bravo ! Trouvé en 3 essai(s).
Score de la partie : -0.02
Nouveau joueur enregistré : tom2

 pseudo : yomi
INFO:
1 - Facile
2 - Moyen
3 - Difficile
Choisissez le numéro correspondant pour jouer !
3
Le nombre secret est compris entre -20 et 120. Vous avez 8 essais.
Plus votre score est petit plus vous en avez un meilleur!
Entrez un nombre pour deviner le nombre secret : 108
Bravo ! Trouvé en 1 essai(s).
Score de la partie : 0.0
Nouveau joueur enregistré : yomi
```

## Structure du code

| Fichier          | Contenu |
|------------------|---------|
| `utilitaires.py` | `convertir_en_entier(texte)` : convertit une saisie en entier, renvoie `None` si impossible. `ouvrir_fichier(nom_fichier="historique.csv", mode="r")` : ouvre un fichier en gérant les erreurs. |
| `logic.py`       | Fonctions nécessaires au déroulement du jeu : `generer_nombre(a, b)` (tire le secret avec `random.randint`, bornes incluses), `demander_nombre()` (redemande jusqu'à une saisie valide), `verifier_proposition(secret, proposition)` (renvoie `-1` trop petit, `1` trop grand, `0` trouvé). |
| `game.py`        | `jouer_partie(a, b, max_essai)` : boucle de jeu complète, et `calculer_score(nbr_essai, a, b, max_essai)` qui calcule le score. |
| `history.py`     | `historique(nom_joueur, nouveau_score, nbr_essai, nom_fichier="historique.csv")` : crée et met à jour le fichier d'historique. |
| `main.py`        | Programme principal (sert aussi de point d'essai). |

> Point intéressant de `history.py` : la fonction vérifie d'abord si le joueur existe déjà dans le fichier avant de l'ajouter, ce qui garantit une seule ligne par joueur dans la base (au format CSV).

## Pistes d'amélioration

- Option « Rejouer ? » et interface graphique
- Mode « l'ordinateur devine » (recherche dichotomique): joueur vs ordinateur

## Limites connues

- L'historique n'enregistre pas le niveau choisi. Le score intègre déjà la difficulté, ce qui rend la comparaison raisonnable, mais enregistrer le niveau qui  reste utile pour l'affichage.
- L'historique ne conserve que le meilleur score de chaque joueur.


## Licence

Distribué sous licence MIT. Voir le fichier `LICENSE`.