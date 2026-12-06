from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from authentication.models import User

# On affiche nos utilisateurs dans l'admin, avec la page standard de Django
admin.site.register(User, UserAdmin)
