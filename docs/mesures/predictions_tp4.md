# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (LIFO), une `list` avec `append` et `pop` | Empiler et dépiler au sommet (fin de la liste) | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | File (FIFO), `collections.deque` | Enfiler à une extrémité, défiler à l'autre (`append` et `popleft`) | O(1) |
| Retrouver un produit par sa référence (SKU) | Dictionnaire (table de hachage) : clé = SKU, valeur = produit | Calcul du hash puis accès direct à la case | O(1) en moyenne (O(n) dans le pire cas, si beaucoup de collisions) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | Décaler tous les éléments restants d'une position vers la gauche | O(n) |

**Prédiction :** si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra **100 unités** pour 100 000. La complexité est O(n), donc le temps est proportionnel à n. Avec 100 fois plus de produits, il faut 100 fois plus de temps.

## Mesures

Résultat brut de `python -m mesures.mesure_tp4` :

```
            n | linéaire (ms) |    index (ms) |   pop(0) (ms) |  popleft (ms)
         1000 |       0.11666 |       0.00029 |       0.20010 |       0.07790
        10000 |       0.54392 |       0.00016 |       7.61610 |       0.53030
       100000 |      10.81983 |       0.00030 |    1254.97270 |       5.84550
```

Pour `pop(0)` et `popleft`, le script mesure le temps pour **vider toute la structure** (n appels), pas pour un seul appel.

### Facteur de croissance quand n est multiplié par 10

| Colonne | 1 000 → 10 000 | 10 000 → 100 000 | Total (n ×100) | Prédit | Conforme ? |
|---|---|---|---|---|---|
| linéaire | ×4,7 | ×19,9 | ×93 | ×10 par palier (O(n)) | Oui : la moyenne par palier vaut ≈ ×9,6. Le premier palier est bas car 0,1 ms est surtout du temps fixe. |
| index | ×0,55 | ×1,9 | ≈ ×1 | ×1 (O(1)) | Oui : 0,00029, 0,00016 et 0,00030 ms sont la même valeur au bruit du chronomètre près. |
| `pop(0)` | ×38 | ×165 | ×6 275 | ×100 par palier pour vider (O(n) par appel × n appels = O(n²)) | Oui, au même ordre de grandeur. Le second palier dépasse ×100 : à 100 000 éléments la liste ne tient plus dans le cache du processeur, donc chaque déplacement coûte plus cher. |
| `popleft` | ×6,8 | ×11,0 | ×75 | ×10 par palier (O(1) par appel × n appels = O(n)) | Oui. |

### Ce que cela montre

- **Recherche :** à 100 000 produits, l'accès par index (≈ 0,0003 ms) est environ 36 000 fois plus rapide que le parcours linéaire (10,8 ms). C'est l'argument pour indexer le catalogue par SKU.
- **File :** à 100 000 éléments, vider avec `popleft` (5,8 ms) est environ 215 fois plus rapide qu'avec `pop(0)` (1 255 ms). C'est pourquoi `FileCommandes` utilise un `deque`.

### Pourquoi vider une liste avec `pop(0)` est-il si lent, alors qu'un seul appel paraît instantané ?

Un seul `pop(0)` retire le premier élément puis décale tous les suivants d'une place : c'est une copie mémoire rapide (environ une microseconde pour 1 000 éléments). Mais vider la liste demande n appels, et chacun décale ce qui reste : (n−1) + (n−2) + … + 1 ≈ n²/2 déplacements. À n = 1 000, cela fait environ 500 000 déplacements, négligeable. À n = 100 000, cela fait environ 5 milliards de déplacements, soit à peu près 40 Go de mémoire copiés (8 octets par élément), d'où plus d'une seconde.

Un `deque` est une chaîne de blocs de 64 éléments : `popleft` avance un indice dans le premier bloc, et son coût ne dépend pas du nombre d'éléments restants.

### Réserves

- Le facteur de la recherche linéaire est seulement ×4,7 entre 1 000 et 10 000 : à 0,1 ms, le temps fixe domine. Je compare donc 1 000 à 100 000.
- Les valeurs de l'index ne diffèrent que par le bruit du chronomètre ; ce qui compte, c'est qu'elles restent plates.
- Chaque mesure est la médiane de 5 séries, et j'ai relancé le script plusieurs fois pour confirmer la tendance.

