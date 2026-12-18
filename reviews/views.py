from itertools import chain

from django.contrib.auth.decorators import login_required
from django.db.models import CharField, Value
from django.shortcuts import get_object_or_404, redirect, render

from reviews.forms import ReviewForm, TicketForm
from reviews.models import Review, Ticket


def get_user_posts(user):
    """Les billets et critiques d'un utilisateur, les plus récents en haut."""
    # content_type dit au gabarit si le post est un billet ou une critique
    tickets = Ticket.objects.filter(user=user).annotate(
        content_type=Value("TICKET", CharField())
    )
    reviews = Review.objects.filter(user=user).annotate(
        content_type=Value("REVIEW", CharField())
    )
    # On mélange les deux listes, puis on trie par date
    return sorted(
        chain(tickets, reviews),
        key=lambda post: post.time_created,
        reverse=True,
    )


@login_required
def flux(request):
    """Le flux : la première page après la connexion.

    Pour l'instant, il montre seulement mes billets et mes critiques.
    Jour 11 : on ajoutera les posts des personnes suivies.
    """
    posts = get_user_posts(request.user)
    return render(request, "reviews/flux.html", context={"posts": posts})


@login_required
def posts(request):
    """Page « Vos posts » : mes billets et mes critiques, à modifier."""
    posts = get_user_posts(request.user)
    return render(request, "reviews/posts.html", context={"posts": posts})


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
            return redirect("posts")
    return render(
        request, "reviews/ticket_update.html", context={"form": form}
    )


@login_required
def ticket_delete(request, ticket_id):
    """Supprimer un de mes billets, après confirmation."""
    ticket = get_object_or_404(Ticket, id=ticket_id, user=request.user)
    if request.method == "POST":
        ticket.delete()
        return redirect("posts")
    return render(
        request, "reviews/ticket_delete.html", context={"ticket": ticket}
    )


@login_required
def review_create(request, ticket_id):
    """Écrire une critique en réponse à un billet."""
    ticket = get_object_or_404(Ticket, id=ticket_id)
    # Un billet ne reçoit qu'une seule critique
    if ticket.review_set.exists():
        return redirect("flux")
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


@login_required
def review_update(request, review_id):
    """Modifier une de mes critiques."""
    review = get_object_or_404(Review, id=review_id, user=request.user)
    form = ReviewForm(instance=review)
    if request.method == "POST":
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect("posts")
    return render(
        request,
        "reviews/review_update.html",
        context={"form": form, "ticket": review.ticket},
    )


@login_required
def review_delete(request, review_id):
    """Supprimer une de mes critiques, après confirmation."""
    review = get_object_or_404(Review, id=review_id, user=request.user)
    if request.method == "POST":
        review.delete()
        return redirect("posts")
    return render(
        request, "reviews/review_delete.html", context={"review": review}
    )


@login_required
def ticket_and_review_create(request):
    """Créer un billet et sa critique en une seule fois."""
    # prefix : les deux formulaires sont dans la même balise <form>,
    # le préfixe évite que leurs champs se mélangent
    ticket_form = TicketForm(prefix="ticket")
    review_form = ReviewForm(prefix="review")
    if request.method == "POST":
        ticket_form = TicketForm(
            request.POST, request.FILES, prefix="ticket"
        )
        review_form = ReviewForm(request.POST, prefix="review")
        # On n'enregistre rien si un seul des deux formulaires a une erreur
        if ticket_form.is_valid() and review_form.is_valid():
            ticket = ticket_form.save(commit=False)
            ticket.user = request.user
            ticket.save()
            review = review_form.save(commit=False)
            review.ticket = ticket
            review.user = request.user
            review.save()
            return redirect("flux")
    return render(
        request,
        "reviews/ticket_and_review_create.html",
        context={"ticket_form": ticket_form, "review_form": review_form},
    )
