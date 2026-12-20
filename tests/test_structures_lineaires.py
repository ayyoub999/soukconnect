from decimal import Decimal

import pytest

from soukconnect.actions_panier import AjouterArticle, ChangerQuantite, Historique, RetirerArticle
from soukconnect.catalogue import Catalogue, ProduitIntrouvable
from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.cooperative import Cooperative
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


# --- Historique (Command + pile d'annulation) ----------------------------------------


def huile() -> ProduitEnStock:
    return ProduitEnStock("ARG-250", "Huile d'argan 250 ml", Decimal("149.90"), 20)


def test_annuler_le_dernier_ajout():
    panier, produit, historique = Panier(YOUSSEF), huile(), Historique()
    historique.executer(AjouterArticle(panier, produit, 2))
    historique.executer(AjouterArticle(panier, produit, 3))
    assert panier.quantite_de(produit) == 5
    historique.annuler()
    assert panier.quantite_de(produit) == 2


def test_annuler_un_retrait_remet_la_bonne_quantite():
    panier, produit, historique = Panier(YOUSSEF), huile(), Historique()
    historique.executer(AjouterArticle(panier, produit, 4))
    historique.executer(RetirerArticle(panier, produit))
    assert panier.est_vide()
    historique.annuler()
    assert panier.quantite_de(produit) == 4


def test_annuler_puis_retablir_un_changement_de_quantite():
    panier, produit, historique = Panier(YOUSSEF), huile(), Historique()
    historique.executer(AjouterArticle(panier, produit, 1))
    historique.executer(ChangerQuantite(panier, produit, 6))
    assert historique.annuler() == "Quantité de Huile d'argan 250 ml passée à 6"
    assert panier.quantite_de(produit) == 1
    historique.retablir()
    assert panier.quantite_de(produit) == 6


def test_annuler_sans_historique_ne_fait_rien():
    historique = Historique()
    assert historique.annuler() is None
    assert not historique.peut_annuler()


def test_une_nouvelle_action_efface_les_actions_retablissables():
    panier, produit, historique = Panier(YOUSSEF), huile(), Historique()
    historique.executer(AjouterArticle(panier, produit, 1))
    historique.annuler()
    historique.executer(AjouterArticle(panier, produit, 2))
    assert not historique.peut_retablir()


# --- Catalogue indexé ------------------------------------------------------------------


def test_trouver_par_reference():
    catalogue = Catalogue()
    produit = huile()
    catalogue.ajouter(produit)
    assert catalogue.trouver("ARG-250") is produit
    assert "ARG-250" in catalogue
    assert catalogue.rechercher_lineaire("ARG-250") is produit


def test_reference_inconnue():
    with pytest.raises(ProduitIntrouvable):
        Catalogue().trouver("XXX-000")


def test_un_sku_ne_peut_pas_etre_ajoute_deux_fois():
    catalogue = Catalogue()
    catalogue.ajouter(huile())
    with pytest.raises(ValueError):
        catalogue.ajouter(huile())


def test_index_par_cooperative():
    mogador = Cooperative("Coopérative Argan Mogador", "Essaouira")
    catalogue = Catalogue()
    catalogue.ajouter(ProduitEnStock("ARG-250", "Huile", Decimal("149.90"), 5, mogador))
    catalogue.ajouter(ProduitEnStock("ARG-310", "Amlou", Decimal("89"), 5, mogador))
    catalogue.ajouter(ProduitEnStock("POT-12", "Tajine", Decimal("220"), 5))
    assert [p.sku for p in catalogue.par_cooperative(mogador.nom)] == ["ARG-250", "ARG-310"]
    catalogue.retirer("ARG-250")
    assert len(catalogue) == 2
    assert [p.sku for p in catalogue.par_cooperative(mogador.nom)] == ["ARG-310"]
