# Modèle objet de SoukConnect (TP2 et TP3)

```mermaid
classDiagram
    class Cooperative {
        -nom: str
        -ville: str
        +publier(produit)
        +valeur_stock() Decimal
    }
    
    class Produit {
        <<abstract>>
        -sku: str
        -nom: str
        -prix: Decimal
        +poids_kg()* Decimal
        +delai_livraison_jours()* int
        +est_disponible(quantite) bool
        +reserver(quantite)
        +liberer(quantite)
        +valeur_stock() Decimal
    }
    class ProduitEnStock {
        -stock: int
        +reapprovisionner(quantite)
    }
    class ProduitSurMesure {
        -delai_fabrication_jours: int
    }
    class ProduitNumerique
    class Client {
        -nom: str
        -email: str
        -ville: str
        +est_pro() bool
    }
    class Panier {
        +ajouter(produit, quantite)
        +retirer(produit, quantite)
        +changer_quantite(produit, quantite)
        +sous_total() Decimal
    }
    class LignePanier {
        +quantite: int
        +sous_total() Decimal
    }
    class Commande {
        -numero: str
        -statut: StatutCommande
        +depuis_panier(panier)$ Commande
        +payer(moyen) RecuPaiement
        +expedier()
        +livrer()
        +annuler()
        +total() Decimal
    }
    class LigneCommande {
        +prix_unitaire: Decimal
        +quantite: int
    }
    class MoyenPaiement {
        <<abstract>>
        +libelle: str
        +payer(montant)* RecuPaiement
    }
    class PaiementCarte
    class PaiementVirement
    class PaiementLivraison {
        +PLAFOND: Decimal
    }
    class PaiementMobile


    class PasserelleBancaire {
        <<interface>>
        +debiter(jeton, montant) str
    }
    class RecuPaiement {
        +moyen: str
        +montant: Decimal
        +reference: str
        +encaisse: bool
    }
    Cooperative "1" o-- "*" Produit : publie
    Produit <|-- ProduitEnStock
    Produit <|-- ProduitSurMesure
    Produit <|-- ProduitNumerique
    Panier "1" *-- "*" LignePanier
    LignePanier --> Produit
    Panier --> Client
    Commande "1" *-- "1..*" LigneCommande
    LigneCommande --> Produit
    Commande --> Client
    MoyenPaiement <|-- PaiementCarte
    MoyenPaiement <|-- PaiementVirement
    MoyenPaiement <|-- PaiementLivraison
    MoyenPaiement <|-- PaiementMobile
    PaiementCarte --> PasserelleBancaire
    PasserelleBancaire <|.. PasserelleSimulee
    MoyenPaiement ..> RecuPaiement : produit
```

`*` après une méthode = abstraite (à définir dans chaque sous-classe).

## Choix de conception

- Le stock ne se modifie que par `reserver()`, `liberer()` et `reapprovisionner()` : il ne devient jamais négatif.
- Les prix sont des `Decimal`, jamais des `float` : `0.1 + 0.2 != 0.3` en virgule flottante.
- Le panier vérifie la disponibilité ; la commande réserve le stock (tout ou rien : si une ligne échoue, les réservations déjà faites sont défaites).
- La ligne de commande fige le prix : un changement de prix ultérieur ne modifie pas une commande passée.
- Le cycle de vie de la commande est décrit par une table de transitions (`TRANSITIONS`).
- `Produit` est abstraite : un produit « générique » n'existe pas. Chaque sous-classe définit son poids et son délai de livraison (polymorphisme) ; seul `ProduitEnStock` gère un stock.
- Les moyens de paiement partagent un contrat (`MoyenPaiement.payer`). La banque est cachée derrière l'interface `PasserelleBancaire` : en test et en démo on utilise `PasserelleSimulee`, en production une vraie passerelle.
- Le numéro de carte complet n'est jamais conservé : seuls les 4 derniers chiffres et un jeton restent dans l'objet.
- Un reçu (`RecuPaiement`) indique si l'argent est réellement encaissé : vrai pour la carte, faux pour un virement ou un paiement à la livraison.
