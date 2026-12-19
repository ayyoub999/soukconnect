"""Le client de la plateforme."""

import re

MOTIF_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.IGNORECASE)


class Client:
    """Un acheteur de SoukConnect."""

    def __init__(self, nom: str, email: str, ville: str, est_pro: bool = False):

        # 1. Refuser un nom vide
        if not nom or not nom.strip():
            raise ValueError("Le nom ne peut pas être vide.")

        # 2. Vérifier le format de l'e-mail
        if not MOTIF_EMAIL.fullmatch(email):
            raise ValueError("Adresse e-mail invalide.")

        # 3. Stocker les valeurs dans des attributs privés
        self.__nom = nom.strip()
        self.__email = email.lower()
        self.__ville = ville
        self.__est_pro = est_pro

    # Propriétés en lecture seule
    @property
    def nom(self):
        return self.__nom

    @property
    def email(self):
        return self.__email

    @property
    def ville(self):
        return self.__ville

    # Vérifier si le client est professionnel
    def est_pro(self) -> bool:
        return self.__est_pro

    # Deux clients sont égaux si leurs e-mails sont identiques
    def __eq__(self, autre):
        if not isinstance(autre, Client):
            return NotImplemented
        return self.__email == autre.__email

    # Calculer le hash à partir de l'e-mail
    def __hash__(self):
        return hash(self.__email)

    # Représentation de l'objet
    def __repr__(self):
        return (
            f"Client(nom={self.__nom!r}, email={self.__email!r}, "
            f"ville={self.__ville!r}, est_pro={self.__est_pro})"
        )
