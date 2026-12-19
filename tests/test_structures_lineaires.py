from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.file_commandes import FileChainee, FileCommandes, FileVide
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.pile import Pile, PileVide
from soukconnect.produit import ProduitEnStock

# --- Pile ---------------------------------------------------------------------------


def test_pile_lifo():
    pile = Pile()
    for element in "ABC":
        pile.empiler(element)
    assert [pile.depiler() for _ in range(3)] == ["C", "B", "A"]


def test_depiler_une_pile_vide():
    with pytest.raises(PileVide):
        Pile().depiler()


# --- File chaînée --------------------------------------------------------------------


def test_file_chainee_fifo():
    file = FileChainee()
    for element in [1, 2, 3]:
        file.enfiler(element)
    assert file.defiler() == 1
    file.enfiler(4)
    assert list(file) == [2, 3, 4]
    assert len(file) == 3


def test_file_chainee_se_vide_proprement():
    file = FileChainee()
    file.enfiler("SC-1001")
    file.defiler()
    assert file.est_vide()
    file.enfiler("SC-1002")  # la queue a bien été remise à zéro
    assert file.tete() == "SC-1002"


def test_defiler_une_file_vide():
    with pytest.raises(FileVide):
        FileChainee().defiler()


# --- Pile : cas supplémentaires ---


def test_sommet_ne_retire_rien():
    pile = Pile()
    pile.empiler(1)
    pile.empiler(2)
    assert pile.sommet() == 2
    assert len(pile) == 2


def test_sommet_d_une_pile_vide():
    with pytest.raises(PileVide):
        Pile().sommet()


def test_vider_une_pile():
    pile = Pile()
    pile.empiler("x")
    pile.vider()
    assert pile.est_vide()
    assert len(pile) == 0


def test_tete_d_une_file_vide():
    with pytest.raises(FileVide):
        FileChainee().tete()


# --- File des commandes à préparer ---

YOUSSEF = Client("Youssef Alaoui", "youssef@example.ma", "Casablanca")


def commande(payee: bool = True) -> Commande:
    produit = ProduitEnStock("ARG-250", "Huile d'argan 250 ml", Decimal("149.90"), 10)
    panier = Panier(YOUSSEF)
    panier.ajouter(produit)
    nouvelle = Commande.depuis_panier(panier)
    if payee:
        nouvelle.payer(PaiementLivraison())
    return nouvelle


def test_les_commandes_sortent_dans_l_ordre_d_arrivee():
    file = FileCommandes()
    premiere, deuxieme, troisieme = commande(), commande(), commande()
    for c in (premiere, deuxieme, troisieme):
        file.ajouter(c)
    assert [file.prochaine() for _ in range(3)] == [premiere, deuxieme, troisieme]


def test_une_commande_non_payee_est_refusee():
    file = FileCommandes()
    with pytest.raises(ValueError):
        file.ajouter(commande(payee=False))
    assert len(file) == 0


def test_consulter_ne_retire_pas():
    file = FileCommandes()
    assert file.consulter() is None
    premiere = commande()
    file.ajouter(premiere)
    file.ajouter(commande())
    assert file.consulter() is premiere
    assert len(file) == 2


def test_prochaine_sur_une_file_vide():
    with pytest.raises(FileVide):
        FileCommandes().prochaine()


def test_position_dans_la_file():
    file = FileCommandes()
    premiere, deuxieme = commande(), commande()
    file.ajouter(premiere)
    file.ajouter(deuxieme)
    assert file.position(premiere.numero) == 1
    assert file.position(deuxieme.numero) == 2
    file.prochaine()
    assert file.position(deuxieme.numero) == 1  # elle avance quand la file se vide


def test_position_d_une_commande_absente():
    with pytest.raises(KeyError):
        FileCommandes().position("SC-9999")
