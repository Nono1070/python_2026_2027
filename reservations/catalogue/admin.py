from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Artist, UserMeta

# Artistes
admin.site.register(Artist)


# Ajoute le bloc "langue" dans la page d'un utilisateur
class UserMetaInline(admin.StackedInline):
    model = UserMeta
    can_delete = False
    verbose_name_plural = "user_meta"


# Nouvelle page admin des utilisateurs, avec le bloc UserMeta
class UserAdmin(BaseUserAdmin):
    inlines = [UserMetaInline]


# On remplace la page User de Django par la nôtre
admin.site.unregister(User)
admin.site.register(User, UserAdmin)
