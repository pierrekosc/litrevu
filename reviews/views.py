from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from reviews.forms import ReviewForm, TicketForm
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


@login_required
def ticket_update(request, ticket_id):
    """Modifier un de mes billets."""
    ticket = get_object_or_404(Ticket, id=ticket_id, user=request.user)
    form = TicketForm(instance=ticket)
    if request.method == "POST":
        form = TicketForm(request.POST, request.FILES, instance=ticket)
        if form.is_valid():
            form.save()
            return redirect("flux")
    return render(
        request, "reviews/ticket_update.html", context={"form": form}
    )


@login_required
def ticket_delete(request, ticket_id):
    """Supprimer un de mes billets, après confirmation."""
    ticket = get_object_or_404(Ticket, id=ticket_id, user=request.user)
    if request.method == "POST":
        ticket.delete()
        return redirect("flux")
    return render(
        request, "reviews/ticket_delete.html", context={"ticket": ticket}
    )


@login_required
def review_create(request, ticket_id):
    """Écrire une critique en réponse à un billet."""
    ticket = get_object_or_404(Ticket, id=ticket_id)
    form = ReviewForm()
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.ticket = ticket
            review.user = request.user
            review.save()
            return redirect("flux")
    return render(
        request,
        "reviews/review_create.html",
        context={"form": form, "ticket": ticket},
    )
