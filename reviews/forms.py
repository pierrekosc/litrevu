from django import forms

from reviews.models import Ticket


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
