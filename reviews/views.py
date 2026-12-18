from itertools import chain

from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db.models import CharField, Q, Value
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from reviews.forms import FollowForm, ReviewForm, TicketForm
from reviews.models import Review, Ticket, UserFollows


def sort_posts(tickets, reviews):
    """Mélange billets et critiques, les plus récents en haut."""
    # content_type dit au gabarit si le post est un billet ou une critique
    tickets = tickets.annotate(content_type=Value("TICKET", CharField()))
    reviews = reviews.annotate(content_type=Value("REVIEW", CharField()))
    return sorted(
        chain(tickets, reviews),
        key=lambda post: post.time_created,
        reverse=True,
    )


def get_user_posts(user):
    """Les billets et critiques d'un utilisateur (page « Vos posts »)."""
    return sort_posts(
        Ticket.objects.filter(user=user),
        Review.objects.filter(user=user),
    )


def get_flux_posts(user):
    """Les posts du flux, selon les 3 règles du cahier des charges.

    1. mes billets et mes critiques ;
    2. ceux des personnes que je suis ;
    3. les critiques en réponse à mes billets, même d'un inconnu.
    """
    # Les personnes que je suis (une liste d'identifiants)
    followed_users = UserFollows.objects.filter(user=user).values(
        "followed_user"
    )
    # Q(...) | Q(...) veut dire « ceci OU cela »
    tickets = Ticket.objects.filter(
        Q(user=user) | Q(user__in=followed_users)
    )
    reviews = Review.objects.filter(
        Q(user=user) | Q(user__in=followed_users) | Q(ticket__user=user)
    )
    return sort_posts(tickets, reviews)


@login_required
def flux(request):
    """Le flux : la première page après la connexion."""
    posts = get_flux_posts(request.user)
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


@login_required
def follows_page(request):
    """Page Abonnements : suivre, voir mes abonnements et mes abonnés."""
    form = FollowForm()
    if request.method == "POST":
        form = FollowForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            User = get_user_model()
            followed_user = User.objects.filter(username=username).first()
            # Les 3 cas d'erreur : on affiche un message sous le champ
            if followed_user is None:
                form.add_error(
                    "username", f"L'utilisateur « {username} » n'existe pas."
                )
            elif followed_user == request.user:
                form.add_error(
                    "username", "Vous ne pouvez pas vous suivre vous-même."
                )
            elif UserFollows.objects.filter(
                user=request.user, followed_user=followed_user
            ).exists():
                form.add_error(
                    "username", f"Vous suivez déjà « {username} »."
                )
            else:
                UserFollows.objects.create(
                    user=request.user, followed_user=followed_user
                )
                return redirect("follows")
    # related_name du modèle : following = qui je suis,
    # followed_by = qui me suit
    following = request.user.following.select_related("followed_user")
    followers = request.user.followed_by.select_related("user")
    return render(
        request,
        "reviews/follows.html",
        context={
            "form": form,
            "following": following,
            "followers": followers,
        },
    )


@login_required
@require_POST
def unfollow(request, follow_id):
    """Ne plus suivre quelqu'un. Seulement en POST, comme une suppression."""
    follow = get_object_or_404(UserFollows, id=follow_id, user=request.user)
    follow.delete()
    return redirect("follows")
