# Rapport de mesures · TP5

**Auteur :** AYYOUB ELIDRISSI  
**Date :** 20/12/2026  
**Machine :** Processeur Intel Core i7-9850H @ 2.60 GHz, mémoire 16 Go, Python 3.15.0.

## 1. Prédictions (écrites AVANT de lancer le script)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(log n + k) | ≈ 1,67 unité |
| Liste triée + bisect | O(log n + k) | ≈ 1,67 unité |
| Construction de l'arbre avec des prix déjà triés | O(n²) | Doubler n multiplie le temps par ≈ 4 |

## 2. Mesures

À compléter après l'exécution de `python -m mesures.bench_tp5`.

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---:|---:|---:|---:|
| 1 000 | — | — | — | — |
| 10 000 | — | — | — | — |
| 100 000 | — | — | — | — |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation

À compléter après avoir obtenu les mesures expérimentales.

1. **Prédiction et mesure :** À comparer à partir des rapports de temps mesurés entre les différentes tailles de données.

2. **Écarts :** Les différences entre les prédictions théoriques et les mesures peuvent s'expliquer par les constantes cachées des algorithmes, les effets du cache processeur, le ramasse-miettes de Python et le coût des opérations sur les objets Decimal.

3. **Recommandation :** Pour l'écran « produits entre 100 et 300 DH » de SoukConnect, une liste triée associée à `bisect` constitue une solution efficace pour effectuer des recherches par intervalle. Un ABR peut également convenir si sa hauteur reste logarithmique, ce qui nécessite un équilibrage de l'arbre. Un ABR classique non équilibré peut devenir dégénéré et perdre son avantage en complexité.

