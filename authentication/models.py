from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Utilisateur de LITRevu.

    Il reprend tout le User de Django (nom, mot de passe...).
    On crée notre propre classe dès le début : on pourra
    y ajouter des champs plus tard sans casser la base.
    """
    pass
