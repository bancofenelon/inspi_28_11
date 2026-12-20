# Jeu du nombre secret : un peu d'algorithmique !

Petit jeu en console écrit en Python : le programme tire un nombre au hasard, et tu dois le deviner en un nombre limité d'essais. À chaque proposition, il indique si ton nombre est trop petit ou trop grand. Un score tient compte du nombre d'essais utilisés **et** de la difficulté du niveau choisi. Ensuite, **OptimaAI**, une intelligence artificielle qui joue la dichotomie parfaite, cherche le même nombre : à toi de la battre !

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
4. Tu gagnes si tu trouves le nombre avant d'épuiser tes essais, et ton temps de réflexion est alors affiché. Sinon, le nombre secret est révélé et **aucun score n'est enregistré**.
5. Une saisie invalide (texte, champ vide) est refusée et **ne consomme pas d'essai**.
6. **Plus ton score est petit, meilleur tu es** (un score négatif est très bon).
7. Une fois ta partie terminée, **OptimaAI joue le même nombre secret** et ses coups sont alors révélés (ils ne le sont qu'après ta partie, pour ne pas te donner d'indice).
8. **Verdict** : le plus petit score gagne ; à score égal, c'est une égalité ; si personne ne trouve, personne ne gagne.
9. Seul **ton** score est enregistré dans l'historique (`historique.csv`), et seulement si tu as trouvé le nombre.

## Niveaux

| Niveau        | Plage      | Valeurs | Essais optimum | Essais donnés | Marge |
|---------------|------------|---------|----------------|---------------|-------|
| 1 - Facile    | 1 à 70     | 70      | 7              | 10            | 3     |
| 2 - Moyen     | 1 à 100    | 100     | 7              | 8             | 1     |
| 3 - Difficile | -20 à 120  | 141     | 8              | 8             | 0     |

> **Essais optimum** : avec une recherche dichotomique parfaite (couper l'intervalle en deux à chaque essai), `N` valeurs demandent `⌈log2(N+1)⌉` essais au plus. La **marge** est la différence entre les essais donnés et cet optimum.
> Au niveau difficile, la marge est nulle : seule la dichotomie parfaite te **garantit** la victoire. Ce n'est pas la seule façon de gagner (selon le nombre secret, on peut le trouver plus tôt), mais toute erreur de méthode devient risquée.

**Info** : avec `n` essais, la dichotomie couvre au plus `2ⁿ − 1` valeurs. L'optimum est donc le plus petit `n` tel que `2ⁿ − 1 ≥ N`, soit `⌈log2(N + 1)⌉` : c'est le nombre minimal d'étapes (ou de bits) pour distinguer `N` possibilités à l'aide de décisions binaires.

<!-- [SUGGESTION 4 — début] Astuce de stratégie, utile à un nouveau joueur. Pour la garder : supprime ces deux lignes de marqueurs. Pour la refuser : supprime tout le bloc. -->
## Astuce : la dichotomie

La meilleure méthode consiste à toujours proposer le **milieu** de l'intervalle encore possible : chaque réponse (« trop petit » ou « trop grand ») élimine la moitié des valeurs.

Exemple au niveau moyen (1 à 100), nombre secret 83 :

| Essai | Proposition | Réponse    | Intervalle restant |
|-------|-------------|------------|--------------------|
| 1     | 50          | Trop petit | 51 à 100           |
| 2     | 75          | Trop petit | 76 à 100           |
| 3     | 88          | Trop grand | 76 à 87            |
| 4     | 81          | Trop petit | 82 à 87            |
| 5     | 84          | Trop grand | 82 à 83            |
| 6     | 82          | Trop petit | 83 à 83            |
| 7     | 83          | Trouvé !   |                    |

Avec 100 valeurs possibles, 7 essais suffisent toujours, quel que soit le nombre secret.
<!-- [SUGGESTION 4 — fin] -->

## Calcul du score

L'objectif est un score qui dépend du nombre d'essais **et** du niveau choisi. Ici, **plus le score est petit, meilleur il est** : on joue « au golf ».

```
optimum = ceil(log2(N + 1))                      N = b - a + 1 (nombre de valeurs possibles)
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
- le classement suit une règle simple : **le plus petit gagne** (-0.88 bat -0.39, qui bat 0, qui bat 1.04).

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
    optimum = math.ceil(math.log2(b - a + 2))   # = ceil(log2(N + 1))
    return round((nbr_essai * max_essai) / (optimum ** 2) - 1, 2)
```

## OptimaAI, l'adversaire

## OptimaAI, l'adversaire

OptimaAI joue la dichotomie parfaite : elle propose toujours le milieu de l'intervalle où le nombre secret se trouve forcément, puis réduit cet intervalle selon le verdict. Elle ne se trompe jamais : elle trouve toujours en au plus le nombre d'essais optimal du niveau.

| Niveau    | Essais d'OptimaAI (au plus) | Score correspondant |
|-----------|-----------------------------|---------------------|
| Facile    | 7                           | 0.43                |
| Moyen     | 7                           | 0.14                |
| Difficile | 8                           | 0.00                |

Jouer exactement comme elle donne l'égalité. Pour la battre, il faut trouver le nombre plus tôt qu'elle : cela demande un peu de chance.

**Constat :** ce jeu enseigne une stratégie, et c'est ce qui le rend intéressant (Inspi_28_11 !). Les coups d'OptimaAI sont révélés après chaque partie : un joueur qui enchaîne les parties peut les observer, s'en inspirer, et comprendre peu à peu la dichotomie. Cette recherche de la meilleure solution développe un état d'esprit utile pour prendre des décisions rationnelles.

## Exemples de parties

```text
pseudo : tom2
INFO:
1 - Facile (1 à 70, 10 essais)
2 - Moyen (1 à 100, 8 essais)
3 - Difficile (-20 à 120, 8 essais)
Choisissez le numéro correspondant pour jouer !  2
Le nombre secret est compris entre 1 et 100. Vous avez 8 essais.
Plus votre score est petit (négatif de préférence), meilleur il est !

Top c'est parti ... ...!
Entrez un nombre pour deviner le nombre secret : 50
Trop petit. Essais restants : 7
Entrez un nombre pour deviner le nombre secret : 75
Trop petit. Essais restants : 6
Entrez un nombre pour deviner le nombre secret : 83
Bravo ! Trouvé en 3 essai(s).
Score de la partie : -0.51
Vous aviez mis 14.32 sec.
OptimaAI avait joué avec vous ...!
OptimaAI a trouvé en 7 essai(s). Score : 0.14
OptimaAI a joué : [50, 75, 88, 81, 84, 82, 83]
Résumé rapide .....
Optima [50, 75, 88, 81, 84, 82, 83]
joueur [50, 75, 83]
Vous battez OptimaAI !
Nouveau joueur enregistré : tom2
```

Une partie perdue (niveau difficile, les huit essais sont épuisés) :

```text
pseudo : yomi
INFO:
1 - Facile (1 à 70, 10 essais)
2 - Moyen (1 à 100, 8 essais)
3 - Difficile (-20 à 120, 8 essais)
Choisissez le numéro correspondant pour jouer !  3
Le nombre secret est compris entre -20 et 120. Vous avez 8 essais.
Plus votre score est petit (négatif de préférence), meilleur il est !

Top c'est parti ... ...!
Entrez un nombre pour deviner le nombre secret : 10
Trop petit. Essais restants : 7
Entrez un nombre pour deviner le nombre secret : 20
Trop petit. Essais restants : 6
Entrez un nombre pour deviner le nombre secret : 30
Trop petit. Essais restants : 5
Entrez un nombre pour deviner le nombre secret : 40
Trop petit. Essais restants : 4
Entrez un nombre pour deviner le nombre secret : 60
Trop petit. Essais restants : 3
Entrez un nombre pour deviner le nombre secret : 70
Trop petit. Essais restants : 2
Entrez un nombre pour deviner le nombre secret : 80
Trop petit. Essais restants : 1
Entrez un nombre pour deviner le nombre secret : 90
Trop petit. Essais restants : 0
Perdu! Le nombre secret était : 108
OptimaAI avait joué avec vous ...!
OptimaAI a trouvé en 7 essai(s). Score : -0.12
OptimaAI a joué : [50, 85, 103, 112, 107, 109, 108]
Résumé rapide .....
Optima [50, 85, 103, 112, 107, 109, 108]
joueur [10, 20, 30, 40, 60, 70, 80, 90]
OptimaAI gagne cette manche !
```

## Structure du code

| Fichier              | Contenu |
|----------------------|---------|
| `utilitaires.py`     | Outils généraux, sans lien avec le jeu : `convertir_en_entier(texte)` (renvoie `None` si impossible) et `ouvrir_fichier(nom_fichier="historique.csv", mode="r")` (ouvre un fichier, le crée s'il n'existe pas). |
| `GamePhilosophia.py` | Les règles du jeu, communes au joueur et à OptimaAI : le dictionnaire `NIVEAUX` (nom, bornes, essais), `calculer_score`, `generer_nombre(a, b)` (bornes incluses), `verifier_proposition(secret, proposition)` (renvoie `-1` trop petit, `1` trop grand, `0` trouvé), `determiner_vainqueur` et `MESSAGES_VERDICT`. |
| `UserGamer.py`       | Les échanges avec le joueur : `identite_joueur()`, `choisir_niveau()`, `demander_nombre()`. |
| `game.py`            | `jouer_partie_for_gamer(a, b, max_essai, nombre_secret)` : la partie du joueur. Renvoie `(score, essais utilisés, propositions)`, avec `None` comme score en cas de défaite. |
| `OptimaAI.py`        | La stratégie dichotomique : `choisir_proposition`, `mettre_a_jour_bornes`, et `jouer_partie_for_optimaAI(...)` qui joue la partie d'OptimaAI avec le même format de retour. |
| `history.py`         | `historique(nom_joueur, nouveau_score, nbr_essai, niveau, nom_fichier="historique.csv")` : crée et met à jour le fichier d'historique. |
| `main.py`            | Programme principal : pseudo, niveau, nombre secret, partie du joueur, partie d'OptimaAI, verdict, enregistrement du score. |

> Point intéressant de `history.py` : la fonction vérifie d'abord si le joueur existe déjà dans le fichier avant de l'ajouter, ce qui garantit une seule ligne par joueur dans la base (au format CSV : pseudo, score, essais, niveau). Un nouveau score ne remplace l'ancien que s'il est **plus petit**. Le fichier `historique.csv` est créé automatiquement lors du premier score enregistré.

<!-- [SUGGESTION 2 — début] Carte des dépendances. Pour la garder : supprime ces deux lignes de marqueurs. Pour la refuser : supprime tout le bloc. -->
### Modularité : Qui importe quoi

`GamePhilosophia.py` ne dépend d'aucun autre fichier du projet : le joueur et OptimaAI jouent donc exactement avec les mêmes règles.

- `UserGamer.py` : `utilitaires`, `GamePhilosophia` (pour `NIVEAUX`)
- `game.py` : `UserGamer`, `GamePhilosophia`
- `OptimaAI.py` : `GamePhilosophia`
- `history.py` : `utilitaires`
- `main.py` : tous les autres sauf `utilitaires`
<!-- [SUGGESTION 2 — fin] -->

## Pistes d'amélioration

- Option « Rejouer ? » et interface graphique
- Refuser les nombres hors de la plage sans consommer d'essai
- Duel tour par tour contre OptimaAI (aujourd'hui, elle joue après toi, sur le même nombre secret)


- Mode inversé : tu choisis un nombre et OptimaAI essaie de le deviner en te demandant « trop petit » ou « trop grand »
- Un **moteur de jeu unique** : une partie devient un objet qui garde son état (nombre secret, essais, verdict) et reçoit les coups un par un. Le joueur, OptimaAI et d'autres robots l'utilisent tous, sans que la boucle de jeu dépende de `input()` ou de `print()`. On pourrait alors simuler des milliers de parties pour comparer des stratégies, et brancher facilement une interface graphique ou web
- Une version jouable en ligne depuis un simple lien, sans rien cloner (par exemple une application Streamlit déployée depuis GitHub, ou Python dans le navigateur avec Pyodide/PyScript sur GitHub Pages)
- Enregistrer la durée dans l'historique, et départager les égalités au temps

## Limites connues

- L'historique ne conserve que le meilleur score de chaque joueur.
- Comparer des joueurs de niveaux différents reste approximatif : le score intègre la difficulté, mais le niveau est enregistré pour l'affichage.
- Une partie perdue n'a pas de score et n'est pas enregistrée.
- Un nombre hors de la plage est accepté et consomme un essai.
- La durée est seulement affichée : elle n'entre ni dans le score ni dans l'historique.

## Message

## Message

Au départ, ce dépôt n'était qu'un petit exercice de révision. Puis l'inspiration est venue d'en faire un truc plus poussé : un jeu, un score pensé pour comparer les niveaux, et un adversaire qui joue la dichotomie parfaite.

Si vous avez des idées d'amélioration, des limites à signaler ou des suggestions, partage-les. Le dépôt est open source : **clone-le, améliore-le, partage-le !**
