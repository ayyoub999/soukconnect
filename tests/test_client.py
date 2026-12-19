import pytest

from soukconnect.client import Client


def test_un_client_valide():
    youssef = Client("Youssef Alaoui", "Youssef@Example.ma", "Casablanca")
    assert youssef.email == "youssef@example.ma"  # normalisée en minuscules
    assert not youssef.est_pro()


@pytest.mark.parametrize("email", ["youssef", "youssef@", "@example.ma", "y ou@ex.ma"])
def test_un_email_invalide_est_refuse(email):
    with pytest.raises(ValueError):
        Client("Youssef", email, "Casablanca")


def test_deux_clients_de_meme_email_sont_egaux():
    assert Client("Y. A.", "y@ex.ma", "Rabat") == Client("Youssef", "Y@EX.MA", "Fès")


def test_un_email_avec_retour_a_la_ligne_final_est_refuse():
    with pytest.raises(ValueError):
        Client("Youssef", "youssef@example.ma\n", "Casablanca")


def test_un_nom_vide_est_refuse():
    with pytest.raises(ValueError):
        Client("   ", "youssef@example.ma", "Casablanca")
