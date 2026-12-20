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

Résultat de `python -m mesures.bench_tp5` (trois exécutions, résultats stables ; tableau de la dernière). Temps en ms **par requête** (fourchette d'environ 10 résultats).

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---:|---:|---:|---:|
| 1 000 | 23 | 0,0865 | 0,0030 | 0,0008 |
| 10 000 | 30 | 0,9077 | 0,0036 | 0,0012 |
| 100 000 | 39 | 9,5473 | 0,0034 | 0,0016 |

Construction d'un arbre dont les prix arrivent déjà triés :

| n | hauteur | construction (ms) |
|---|---:|---:|
| 1 000 | 1 000 | 66,0 |
| 2 000 | 2 000 | 270,0 |
| 4 000 | 4 000 | 1 096,9 |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation

1. **Prédiction et mesure.** Le filtre linéaire suit la prédiction : prévu ×100 quand n est multiplié par 100, mesuré ×110 (0,0865 → 9,5473 ms), soit ×10,5 à chaque palier : c'est bien du O(n). L'arbre binaire est prévu à ≈ ×1,67, mais son temps mesuré est presque plat (×1,1 : 0,0030 → 0,0034 ms) ; sa hauteur, elle, a bien suivi la prédiction (23 → 39, soit ×1,7). Bisect est prévu à ≈ ×1,67 et mesuré à ×2,0 (0,0008 → 0,0016 ms). Enfin, l'arbre alimenté par des prix triés confirme O(n²) : le temps est multiplié par ≈ 4,1 à chaque doublement de n.

2. **Écarts.** Les temps de l'arbre et de bisect ne valent que quelques millièmes de ms : les coûts fixes (appel de fonction, création de la liste résultat, comparaisons de `Decimal`, copie des ~10 résultats) dominent, donc la croissance logarithmique est presque invisible pour l'arbre. Pour bisect, le ×2,0 au lieu de ×1,67 vient de ces mêmes constantes. Le filtre linéaire dépasse un peu ×100 : avec 100 000 objets Python dispersés en mémoire, le cache du processeur est moins efficace, et le ramasse-miettes peut ajouter du bruit.

3. **Recommandation.** Pour l'écran « produits entre 100 et 300 DH », une liste triée avec `bisect` est la plus rapide (0,0016 ms contre 0,0034 ms pour l'arbre à 100 000 produits) et la plus simple si le catalogue change peu. L'arbre devient préférable si l'on ajoute et retire souvent des produits, car insérer dans une liste triée coûte O(n) alors qu'insérer dans l'arbre coûte O(h). Mais il doit rester équilibré (arbre AVL ou rouge-noir, ou reconstruction à partir de la liste triée) : avec des prix insérés dans l'ordre, il dégénère en liste (4 000 prix triés : 1,1 s de construction).


