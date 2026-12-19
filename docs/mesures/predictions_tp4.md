# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (LIFO), une `list` avec `append` et `pop` | Empiler et dépiler au sommet (fin de la liste) | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | File (FIFO), `collections.deque` | Enfiler à une extrémité, défiler à l'autre (`append` et `popleft`) | O(1) |
| Retrouver un produit par sa référence (SKU) | Dictionnaire (table de hachage) : clé = SKU, valeur = produit | Calcul du hash puis accès direct à la case | O(1) en moyenne (O(n) dans le pire cas, si beaucoup de collisions) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | Décaler tous les éléments restants d'une position vers la gauche | O(n) |

**Prédiction :** si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra **100 unités** pour 100 000. La complexité est O(n), donc le temps est proportionnel à n. Avec 100 fois plus de produits, il faut 100 fois plus de temps.