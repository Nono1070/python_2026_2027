from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, UpdateView
from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import logout                      # 🆕
from django.shortcuts import redirect, render, get_object_or_404   # 🆕 get_object_or_404
from django.contrib import messages
from .forms import UserSignUpForm, UserUpdateForm


# ---------- Inscription ----------
class UserSignUpView(UserPassesTestMixin, CreateView):
    form_class = UserSignUpForm
    success_url = reverse_lazy("login")
    template_name = "registration/signup.html"

    def test_func(self):
        return self.request.user.is_anonymous or self.request.user.is_superuser

    def handle_no_permission(self):
        messages.error(self.request, "Vous êtes déjà inscrit !")
        return redirect('home')


# ---------- Consulter son profil ----------
@login_required
def profile(request):
    languages = {
        "fr": "Français",
        "en": "English",
        "nl": "Nederlands",
    }
    user_language = ""
    if hasattr(request.user, 'usermeta'):
        user_language = languages.get(request.user.usermeta.langue, "")

    return render(request, 'user/profile.html', {
        "user_language": user_language,
    })


# ---------- Modifier son profil ----------
class UserUpdateView(UserPassesTestMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    success_url = reverse_lazy("accounts:user-profile")
    template_name = "user/update.html"

    def test_func(self):
        pk_in_url = self.kwargs['pk']
        return (self.request.user.is_authenticated and self.request.user.id == pk_in_url) \
               or self.request.user.is_superuser

    def handle_no_permission(self):
        messages.error(self.request, "Vous n'avez pas l'autorisation d'accéder à cette page !")
        return redirect('accounts:user-profile')

    def form_valid(self, form):
        messages.success(self.request, "Profil modifié avec succès.")
        return super().form_valid(form)


# ---------- Supprimer son compte ----------
@login_required
def delete(request, pk):
    if request.method == 'POST':
        method = request.POST.get('_method', '').upper()
        if method == 'DELETE':
            # On ne peut supprimer QUE son propre compte
            if request.user.id == pk:
                user = get_object_or_404(User, id=pk)
                logout(request)          # 1. on déconnecte
                user.delete()            # 2. on supprime (user_meta suit en CASCADE)
                messages.success(request, "Compte supprimé avec succès.")
            else:
                messages.error(request, "Suppression d'un autre compte interdite !")
            return redirect('home')

    messages.error(request, "Suppression interdite (méthode incorrecte) !")
    return redirect('home')