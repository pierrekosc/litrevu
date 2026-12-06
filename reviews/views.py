from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from reviews.forms import TicketForm
from reviews.models import Ticket


@login_required
def flux(request):
    """Le flux : la première page après la connexion.

    Pour l'instant, il montre seulement mes billets.
    Jour 11 : on ajoutera les critiques et les personnes suivies.
    """
    tickets = Ticket.objects.filter(user=request.user).order_by(
        "-time_created"
    )
    return render(request, "reviews/flux.html", context={"tickets": tickets})


@login_required
def ticket_create(request):
    """Créer un billet pour demander une critique."""
    form = TicketForm()
    if request.method == "POST":
        # request.FILES contient l'image envoyée
        form = TicketForm(request.POST, request.FILES)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.user = request.user
            ticket.save()
            return redirect("flux")
    return render(
        request, "reviews/ticket_create.html", context={"form": form}
    )
