from django.shortcuts import render, redirect
from django.http import Http404
from catalogue.models import Artist
from catalogue.forms import ArtistForm

def index(request):
    artists = Artist.objects.all()
    title = 'Liste des artistes'
    return render(request, 'artist/index.html', {
        'artists': artists,
        'title': title,
    })

def show(request, artist_id):
    try:
        artist = Artist.objects.get(id=artist_id)
    except Artist.DoesNotExist:
        raise Http404('Artiste inexistant')
    title = "Fiche d'un artiste"
    return render(request, 'artist/show.html', {
        'artist': artist,
        'title': title,
    })


def create(request):
    # Formulaire vide (ou rempli avec ce que l'utilisateur a envoyé)
    form = ArtistForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            form.save()                               # crée l'artiste dans la base
            return redirect('catalogue:artist-index') # retour à la liste

    return render(request, 'artist/create.html', {
        'form': form,
    })

def edit(request, artist_id):
    # 1. On récupère l'artiste à modifier
    artist = Artist.objects.get(id=artist_id)
    # 2. On crée le formulaire, prérempli avec cet artiste
    form = ArtistForm(request.POST or None, instance=artist)

    # 3. Si le formulaire a été envoyé (POST) avec _method = PUT
    if request.method == 'POST':
        method = request.POST.get('_method', '').upper()
        if method == 'PUT':
            if form.is_valid():
                form.save()   # enregistre dans la base
                return render(request, 'artist/show.html', {
                    'artist': artist,
                })

    # 4. Sinon (1re visite ou erreur), on affiche le formulaire
    return render(request, 'artist/edit.html', {
        'form': form,
        'artist': artist,
    })

def delete(request, artist_id):
    # On récupère l'artiste, ou on affiche une erreur 404 s'il n'existe pas
    artist = get_object_or_404(Artist, id=artist_id)

    if request.method == 'POST':
        method = request.POST.get('_method', '').upper()
        if method == 'DELETE':
            artist.delete()                           # supprime de la base
            return redirect('catalogue:artist-index') # retour à la liste

    return render(request, 'artist/show.html', {
        'artist': artist,
    })