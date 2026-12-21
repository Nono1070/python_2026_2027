from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.mixins import UserPassesTestMixin
from django.shortcuts import redirect
from django.contrib import messages
from .forms import UserSignUpForm



class UserSignUpView(UserPassesTestMixin, CreateView):
    form_class = UserSignUpForm              # formulaire fourni par Django
    success_url = reverse_lazy("login")           # après l'inscription, on va vers la connexion
    template_name = "registration/signup.html"

    # Qui a le droit de voir cette page ?
    def test_func(self):
        return self.request.user.is_anonymous or self.request.user.is_superuser

    # Que faire si quelqu'un n'a pas le droit ?
    def handle_no_permission(self):
        messages.error(self.request, "Vous êtes déjà inscrit !")
        return redirect('home')