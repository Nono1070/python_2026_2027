from django.contrib import admin
from django.urls import include, path
from django.contrib.auth import views as auth_views
from django.views.generic.base import TemplateView 

urlpatterns = [
    # Toutes les pages d'authentification de Django (login, logout, password_reset...)
    path('', TemplateView.as_view(template_name='home.html'), name='home'), 
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/', include('accounts.urls')), 
    path('catalogue/', include('catalogue.urls')),

    # Mot de passe oublié dans l'admin
    # ⚠️ Ces routes doivent être placées AVANT 'admin/'
    path(
        "admin/password_reset/",
        auth_views.PasswordResetView.as_view(
            extra_context={"site_header": admin.site.site_header}
        ),
        name="admin_password_reset",
    ),
    path(
        "admin/password_reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            extra_context={"site_header": admin.site.site_header}
        ),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            extra_context={"site_header": admin.site.site_header}
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            extra_context={"site_header": admin.site.site_header}
        ),
        name="password_reset_complete",
    ),

    path('admin/', admin.site.urls),
]

admin.site.index_title = "Projet Réservations"
admin.site.site_header = "Projet Réservations - Administration"
admin.site.site_title = "Spectacles"