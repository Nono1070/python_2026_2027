from django.shortcuts import render, get_object_or_404
from catalogue.models import Locality


def index(request):
    localities = Locality.objects.all()
    title = 'Liste des localités'
    return render(request, 'locality/index.html', {
        'localities': localities,
        'title': title,
    })


def show(request, locality_id):
    locality = get_object_or_404(Locality, id=locality_id)
    title = "Fiche d'une localité"
    return render(request, 'locality/show.html', {
        'locality': locality,
        'title': title,
    })