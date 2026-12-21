from django import forms
from django.db import models
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User, Group
from catalogue.models import UserMeta


class UserSignUpForm(UserCreationForm):

    # Les choix possibles pour la langue (valeur en base, texte affiché)
    class Language(models.TextChoices):
        NONE = "", "Choisissez votre langue"
        FRENCH = "fr", "Français"
        ENGLISH = "en", "English"
        DUTCH = "nl", "Nederlands"

    # Les champs du formulaire
    username = forms.CharField(max_length=30)
    first_name = forms.CharField(max_length=60)
    last_name = forms.CharField(max_length=60)
    email = forms.EmailField()
    langue = forms.ChoiceField(choices=Language)   # champ en plus (il n'est pas dans User)

    # Personnaliser les libellés en français
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Login'
        self.fields['password1'].label = 'Mot de passe'
        self.fields['password2'].label = 'Confirmation du mot de passe'
        self.fields['first_name'].label = 'Prénom'
        self.fields['last_name'].label = 'Nom'
        self.fields['username'].help_text = None
        self.fields['password1'].help_text = None
        self.fields['password2'].help_text = None

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2',
            'first_name',
            'last_name',
            'langue',
        ]

    # Ce qui se passe quand on enregistre
    def save(self, commit=True):
        # 1. Créer l'utilisateur
        user = super().save(commit=False)
        user.save()

        # 2. L'ajouter au groupe MEMBER
        member_group = Group.objects.get(name='MEMBER')
        member_group.user_set.add(user)

        # 3. Créer sa ligne user_meta avec la langue choisie
        if self.cleaned_data['langue']:
            user_meta = UserMeta(langue=self.cleaned_data['langue'])
            user_meta.user = user
            user_meta.save()

        return user