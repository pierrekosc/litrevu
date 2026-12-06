from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from authentication.forms import LoginForm, SignupForm


def login_page(request):
    """Page d'accueil : le formulaire de connexion."""
    # Déjà connecté : pas besoin de se reconnecter
    if request.user.is_authenticated:
        return redirect("flux")

    form = LoginForm()
    message = ""
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
            )
            if user is not None:
                login(request, user)
                return redirect("flux")
            message = "Nom d'utilisateur ou mot de passe incorrect."
    return render(
        request,
        "authentication/login.html",
        context={"form": form, "message": message},
    )


@require_POST
def logout_user(request):
    """Déconnexion. Seulement en POST : un simple lien ne suffit pas."""
    logout(request)
    return redirect("login")


def signup_page(request):
    """Page d'inscription. Après l'inscription, on est connecté."""
    if request.user.is_authenticated:
        return redirect("flux")

    form = SignupForm()
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("flux")
    return render(
        request, "authentication/signup.html", context={"form": form}
    )
