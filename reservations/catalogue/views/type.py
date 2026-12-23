from django.shortcuts import render, get_object_or_404
from catalogue.models import Type


def index(request):
    types = Type.objects.all()
    title = 'Liste des types'
    return render(request, 'type/index.html', {
        'types': types,
        'title': title,
    })


def show(request, type_id):
    type = get_object_or_404(Type, id=type_id)
    title = "Fiche d'un type"
    return render(request, 'type/show.html', {
        'type': type,
        'title': title,
    })