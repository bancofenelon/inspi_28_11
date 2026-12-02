# Jeu du nombre secret : un peu d'algorithmique !

Petit jeu en console écrit en Python : l'ordinateur tire un nombre au hasard, et tu dois le deviner en un nombre limité d'essais. À chaque proposition, le programme indique si ton nombre est trop petit ou trop grand. Un score tient compte du nombre d'essais utilisés **et** de la difficulté du niveau choisi.

## Outils

- Python + IDE
- Aucune dépendance externe (uniquement la bibliothèque standard : `random`, `datetime`, `math`, `csv`)

## Lancement

```bash
git clone https://github.com/bancofenelon/inspi_28_11.git
cd inspi_28_11
python main.py
```

## Règles

1. Entre ton pseudo, puis choisis un niveau de difficulté (1, 2 ou 3).
2. Le programme tire un nombre secret dans la plage du niveau (bornes incluses).
3. Propose un nombre : le programme répond « Trop petit » ou « Trop grand ».
4. Tu gagnes si tu trouves le nombre avant d'épuiser tes essais. Sinon, le nombre secret est révélé et **aucun score n'est enregistré**.
5. Une saisie invalide (texte, champ vide) est refusée et **ne consomme pas d'essai**.
6. **Plus ton score est petit, meilleur tu es** (un score négatif est très bon).

## Niveaux

| Niveau        | Plage      | Valeurs | Essais optimum | Essais donnés | Marge |
|---------------|------------|---------|----------------|---------------|-------|
| 1 - Facile    | 1 à 70     | 70      | 7              | 10            | 3     |
| 2 - Moyen     | 1 à 100    | 100     | 7              | 8             | 1     |
| 3 - Difficile | -20 à 120  | 141     | 8              | 8             | 0     |

> **Essais optimum** : avec une recherche dichotomique parfaite (couper l'intervalle en deux à chaque essai), `N` valeurs demandent `⌈log2(N)⌉` essais au plus. La **marge** est la différence entre les essais donnés et cet optimum.
> Au niveau difficile, la marge est nulle : il faut jouer la dichotomie parfaite, sans aucune erreur. Ce niveau est un jeu de méthode, pas de chance.

**Info** : la formule `log2(N)` représente le nombre minimal d'étapes (ou de bits) dans le pire des cas pour distinguer `N` possibilités à l'aide de décisions binaires.

## Calcul du score

L'objectif est un score qui dépend du nombre d'essais **et** du niveau choisi. Ici, **plus le score est petit, meilleur il est** : on joue « au golf ».

```
optimum = ceil(log2(N))                          N = b - a + 1 (nombre de valeurs possibles)
score   = nbr_essai × max_essai / optimum² − 1   (arrondi à 2 décimales)
```

La formule combine deux facteurs :

- **`nbr_essai / optimum`** : comparaison avec la stratégie parfaite. Une valeur de 1.0 signifie « aussi efficace que la dichotomie ».
- **`max_essai / optimum`** : mesure de la marge du niveau. Plus le niveau est serré (peu d'essais en plus de l'optimum), plus ce facteur est petit, donc plus le score est bon.
- **Le `− 1`** : décale l'échelle pour que les très bons scores passent sous zéro.

**Comment lire un score :**

| Score    | Signification |
|----------|---------------|
| Négatif  | Mieux que la référence du niveau |
| 0        | La référence (au difficile : gagner au dernier essai) |
| Positif  | Moins bien que la référence |
| Défaite  | Pas de score, rien n'est enregistré |

**Conséquences :**

- moins d'essais utilisés donne un meilleur score (plus petit) ;
- à nombre d'essais égal, un niveau plus difficile donne un meilleur score ;
- le classement suit une règle simple : **le plus petit gagne** (-0.88 bat -0.39, qui bat 0, qui bat 1.04). Ce n'est pas « le plus proche de zéro ».

| Essais utilisés | Facile (10 essais) | Moyen (8 essais) | Difficile (8 essais) |
|-----------------|--------------------|------------------|----------------------|
| 1               | -0.80              | -0.84            | -0.88                |
| 3               | -0.39              | -0.51            | -0.62                |
| 4               | -0.18              | -0.35            | -0.50                |
| 6               | 0.22               | -0.02            | -0.25                |
| dernier essai   | 1.04               | 0.31             | 0.00                 |

Le score est calculé à partir de `a`, `b` et `max_essai` uniquement : la formule est la même pour tous les niveaux. L'échelle va de -1 (limite théorique, jamais atteinte) à environ 1.04 (victoire au dernier essai du niveau facile).

```python
def calculer_score(nbr_essai, a, b, max_essai):
    """Plus le score est petit, meilleur il est. Négatif = très bon."""
    optimum = math.ceil(math.log2(b - a + 1))
    return round(nbr_essai * max_essai / optimum ** 2 - 1, 2)
```

## Exemple de partie

```text
pseudo : tom2
INFO:
1 - Facile (1 à 70, 10 essais)
2 - Moyen (1 à 100, 8 essais)
3 - Difficile (-20 à 120, 8 essais)
Choisissez le numéro correspondant pour jouer !  2
Le nombre secret est compris entre 1 et 100. Vous avez 8 essais.
Plus votre score est petit (négatif de préférence), meilleur il est !
Entrez un nombre pour deviner le nombre secret : 50
Trop petit. Essais restants : 7
Entrez un nombre pour deviner le nombre secret : 75
Trop petit. Essais restants : 6
Entrez un nombre pour deviner le nombre secret : 83
Bravo ! Trouvé en 3 essai(s).
Score de la partie : -0.51
Nouveau joueur enregistré : tom2

pseudo : yomi
INFO:
1 - Facile (1 à 70, 10 essais)
2 - Moyen (1 à 100, 8 essais)
3 - Difficile (-20 à 120, 8 essais)
Choisissez le numéro correspondant pour jouer !  3
Le nombre secret est compris entre -20 et 120. Vous avez 8 essais.
Plus votre score est petit (négatif de préférence), meilleur il est !
Entrez un nombre pour deviner le nombre secret : 108
Bravo ! Trouvé en 1 essai(s).
Score de la partie : -0.88
Nouveau joueur enregistré : yomi
```

## Structure du code

| Fichier          | Contenu |
|------------------|---------|
| `utilitaires.py` | `convertir_en_entier(texte)` : convertit une saisie en entier, renvoie `None` si impossible. `ouvrir_fichier(nom_fichier="historique.csv", mode="r")` : ouvre un fichier (le crée s'il n'existe pas). |
| `logic.py`       | Le dictionnaire `NIVEAUX` (nom, bornes, essais de chaque niveau) et les fonctions du déroulement du jeu : `identite_joueur()`, `choisir_niveau()`, `generer_nombre(a, b)` (bornes incluses), `demander_nombre()`, `verifier_proposition(secret, proposition)` (renvoie `-1` trop petit, `1` trop grand, `0` trouvé). |
| `game.py`        | `jouer_partie(a, b, max_essai)` : boucle de jeu complète (renvoie `None` comme score en cas de défaite), et `calculer_score(nbr_essai, a, b, max_essai)`. |
| `history.py`     | `historique(nom_joueur, nouveau_score, nbr_essai, niveau, nom_fichier="historique.csv")` : crée et met à jour le fichier d'historique. |
| `main.py`        | Programme principal : pseudo, niveau, partie, enregistrement du score. |

> Point intéressant de `history.py` : la fonction vérifie d'abord si le joueur existe déjà dans le fichier avant de l'ajouter, ce qui garantit une seule ligne par joueur dans la base (au format CSV : pseudo, score, essais, niveau). Un nouveau score ne remplace l'ancien que s'il est **plus petit**.

## Pistes d'amélioration

- Option « Rejouer ? » et interface graphique
- Mode « l'ordinateur devine » (recherche dichotomique) : joueur contre ordinateur
- Refuser les nombres hors de la plage sans consommer d'essai

## Limites connues

- L'historique ne conserve que le meilleur score de chaque joueur.
- Comparer des joueurs de niveaux différents reste approximatif : le score intègre la difficulté, mais le niveau est enregistré pour l'affichage.
- Une partie perdue n'a pas de score et n'est pas enregistrée.

## Licence

Distribué sous licence MIT. Voir le fichier `LICENSE`.