from decimal import Decimal

import pytest

from soukconnect.cooperative import Cooperative
from soukconnect.produit import Produit, ProduitEnStock, ProduitNumerique, ProduitSurMesure

ZARBIA = Cooperative("Coopérative Zarbia", "Azilal")


def tajine() -> ProduitEnStock:
    return ProduitEnStock("POT-12", "Tajine de Safi", Decimal("220"), 5, poids_kg=Decimal("2.5"))


def tapis_sur_mesure() -> ProduitSurMesure:
    return ProduitSurMesure(
        "TAP-90", "Tapis Azilal sur mesure", Decimal("2400"), 21, Decimal("6"), ZARBIA
    )


def atelier_en_ligne() -> ProduitNumerique:
    return ProduitNumerique("ATL-01", "Atelier en ligne : initiation au tissage", Decimal("150"))


def test_produit_est_abstrait():
    with pytest.raises(TypeError):
        Produit("ABC-123", "Générique", Decimal("10"))


def test_un_sur_mesure_est_toujours_disponible():
    assert tapis_sur_mesure().est_disponible(50)


def test_delai_du_sur_mesure_inclut_la_fabrication():
    assert tapis_sur_mesure().delai_livraison_jours() == 21 + 3


def test_un_produit_numerique_ne_pese_rien():
    produit = atelier_en_ligne()
    assert produit.poids_kg == 0
    assert produit.delai_livraison_jours() == 0


def test_valeur_stock_polymorphe():
    cooperative = Cooperative("Coopérative Mixte", "Safi")
    produits = [
        ProduitEnStock("POT-12", "Tajine", Decimal("220"), 5, cooperative),
        ProduitSurMesure("TAP-90", "Tapis", Decimal("2400"), 21, Decimal("6"), cooperative),
    ]
    for produit in produits:
        cooperative.publier(produit)
    assert cooperative.valeur_stock() == Decimal("1100")  # seul le tajine est en stock
