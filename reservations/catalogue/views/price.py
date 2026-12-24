from django.shortcuts import render, get_object_or_404
from catalogue.models import Price


def index(request):
    prices = Price.objects.all()
    title = 'Liste des tarifs'
    return render(request, 'price/index.html', {
        'prices': prices,
        'title': title,
    })


def show(request, price_id):
    price = get_object_or_404(Price, id=price_id)
    title = "Fiche d'un tarif"
    return render(request, 'price/show.html', {
        'price': price,
        'title': title,
    })