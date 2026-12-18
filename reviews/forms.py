from django import forms

from reviews.models import Review, Ticket


class TicketForm(forms.ModelForm):
    """Formulaire pour créer un billet.

    L'auteur (user) n'est pas dans le formulaire :
    la vue le remplit avec l'utilisateur connecté.
    """

    class Meta:
        model = Ticket
        fields = ["title", "description", "image"]
        labels = {
            "title": "Titre",
            "description": "Description",
            "image": "Image",
        }


class ReviewForm(forms.ModelForm):
    """Formulaire pour créer une critique.

    L'auteur (user) et le billet (ticket) ne sont pas dans le formulaire :
    la vue les remplit avec l'utilisateur connecté et le billet choisi.
    """

    class Meta:
        model = Review
        fields = ["headline", "rating", "body"]
        labels = {
            "headline": "Titre",
            "rating": "Note",
            "body": "Commentaire",
        }
        widgets = {
            "rating": forms.RadioSelect(
                choices=[(i, str(i)) for i in range(6)]
            ),
        }


class FollowForm(forms.Form):
    """Formulaire pour suivre quelqu'un : un simple champ texte."""
    username = forms.CharField(max_length=150, label="Nom d'utilisateur")
