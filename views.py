from django.shortcuts import render
from .models import Adherent, Cotisation

def adherent_list(request):
    adherents = Adherent.objects.all()
    return render(request, 'adherent_list.html', {'adherents': adherents})

def cotisation_list(request):
    cotisations = Cotisation.objects.select_related('adherent').all()
    return render(request, 'cotisation_list.html', {'cotisations': cotisations})