from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm


class LoginForm(forms.Form):
    """Formulaire de connexion : nom d'utilisateur et mot de passe."""
    username = forms.CharField(max_length=63, label="Nom d'utilisateur")
    password = forms.CharField(
        max_length=63, label="Mot de passe", widget=forms.PasswordInput
    )


class SignupForm(UserCreationForm):
    """Formulaire d'inscription.

    UserCreationForm donne déjà le mot de passe et sa confirmation.
    On indique seulement notre modèle et le champ nom d'utilisateur.
    """

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ("username",)
