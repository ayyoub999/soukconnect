# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.
Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-12-16 | TP1 | Claude | « Aide-moi à faire les TP : installation, fichiers du TP1, erreurs pytest et ruff » | Commandes et contenu des fichiers (repris de l'énoncé) | Fichiers créés à la main ; nom `outils.p` corrigé en `outils.py` | `python -m pytest` (4 passed) et `ruff check .` |
| 2026-12-17 | TP1 | Claude | « Donne-moi une description pour ma pull request » | Titre et description proposés | Compte GitHub corrigé dans le README | Relecture de Files changed |
| 2026-12-17 | TP1 | Claude | « Revérifie les 9 étapes du TP1 » | Liste des étapes manquantes | Rien | Pull request et tag sur GitHub |
| 2026-12-18 | TP2 | Claude | « Explique les étapes du TP2 et donne le code des classes » | Code de Cooperative, Produit, Commande, demo (conforme à l'énoncé) | Fichiers retapés à la main, déplacés dans les bons dossiers après erreurs | `pytest` (52 passed), `ruff check` |
| 2026-12-18 | TP2 | Claude | « Donne-moi le code complet des méthodes du panier, mon essai n'a pas marché » | Les 8 méthodes de Panier | Aucune modification | Relecture méthode par méthode, 10 tests verts |
| 2026-12-18 | TP2 | Claude | « Modélise les produits et les paiements de SoukConnect en Python orienté objet. » | Rien : code non intégré au projet (audit seulement) | Défauts trouvés : Produit dupliqué sans stock, paiement carte factice, statut modifiable de l'extérieur, ValueError générique, aucun test. À refaire : réutiliser le Produit du TP2 | Audit avec la liste de défauts du TP |
| 2026-12-19 | TP3 | Claude | « Vérifie ce que j'ai fait, corrige et complète ce qui manque » | Paiement par virement et à la livraison, 4 corrections (e-mail, Luhn, `Panier.retirer`, poids), tests et docs associés | Corrections relues et comprises : `fullmatch` rejette un e-mail terminé par un retour à la ligne ; `except Exception` rend le stock quelle que soit l'erreur ; `Panier.retirer` valide la quantité d'abord ; le poids doit être un Decimal | `pytest` (103 passed), `ruff check` et `ruff format --check` |
| 2026-12-19 | TP3 | Claude | « Continue le TP3 » (Produit abstrait, sous-classes, moyens de paiement) | Code de Produit et ProduitEnStock, ProduitNumerique, paiement.py (contrat, carte, Luhn), conformes à l'énoncé | PaiementVirement et PaiementLivraison écrits par moi ; tests ajoutés ; référence de livraison alignée sur l'énoncé | `pytest`, `ruff check`, `ruff format --check` |
| 2026-12-19 | TP3 | Claude | « Continue » (remises, commande polymorphe, paiement mobile, tests) | Code de remise.py, commande.py, PaiementMobile et tests, conformes à l'énoncé | Corrections de mon côté conservées (`except Exception`, `fullmatch`, poids) ; `PaiementVirement` et `PaiementLivraison` écrits par moi | `pytest` (103 passed), `ruff check`, démo exécutée |
| 2026-12-20 | TP4 | Claude | « Continue » (pile, file, Historique, catalogue, script de mesure) puis aide à la rédaction de l'interprétation des mesures | Code de pile.py, file chaînée, actions_panier.py (sauf RetirerArticle et ChangerQuantite), catalogue.py, scripts de mesure ; texte d'interprétation rédigé avec l'IA | `FileCommandes` et les 2 actions écrites par moi ; prédictions écrites seul avant de coder (IA éteinte) ; interprétation relue et comprise | `pytest` (127 passed), `ruff check`, script de mesure exécuté |

