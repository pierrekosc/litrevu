"""Les adresses du site LITRevu."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

import authentication.views
import reviews.views

urlpatterns = [
    path("admin/", admin.site.urls),
    # Connexion, déconnexion, inscription
    path("", authentication.views.login_page, name="login"),
    path("logout/", authentication.views.logout_user, name="logout"),
    path("signup/", authentication.views.signup_page, name="signup"),
    # Flux, billets et critiques
    path("flux/", reviews.views.flux, name="flux"),
    path("posts/", reviews.views.posts, name="posts"),
    path(
        "ticket/create/", reviews.views.ticket_create, name="ticket-create"
    ),
    path(
        "ticket/<int:ticket_id>/update/",
        reviews.views.ticket_update,
        name="ticket-update",
    ),
    path(
        "ticket/<int:ticket_id>/delete/",
        reviews.views.ticket_delete,
        name="ticket-delete",
    ),
    path(
        "ticket/<int:ticket_id>/review/",
        reviews.views.review_create,
        name="review-create",
    ),
    path(
        "review/<int:review_id>/update/",
        reviews.views.review_update,
        name="review-update",
    ),
    path(
        "review/<int:review_id>/delete/",
        reviews.views.review_delete,
        name="review-delete",
    ),
    path(
        "review/create/",
        reviews.views.ticket_and_review_create,
        name="ticket-and-review-create",
    ),
    # Abonnements
    path("follows/", reviews.views.follows_page, name="follows"),
    path(
        "follows/<int:follow_id>/unfollow/",
        reviews.views.unfollow,
        name="unfollow",
    ),
]

# En développement, Django sert lui-même les images envoyées
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL, document_root=settings.MEDIA_ROOT
    )
