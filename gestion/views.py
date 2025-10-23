from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from .models import Adherent, Cotisation
from .forms import AdherentForm, UserRegistrationForm, CotisationForm

@login_required
def adherent_list(request):
    adherents = Adherent.objects.all()
    return render(request, 'gestion/liste_adherents.html', {'adherents': adherents})

@login_required
def cotisation_list(request):
    cotisations = Cotisation.objects.select_related('adherent').all()
    return render(request, 'gestion/cotisation_list.html', {'cotisations': cotisations})

@login_required
def adherent_detail(request, pk):
    adherent = get_object_or_404(Adherent, pk=pk)
    if request.method == 'POST':
        form = CotisationForm(request.POST)
        if form.is_valid():
            cotisation = form.save(commit=False)
            cotisation.adherent = adherent
            cotisation.save()
            messages.success(request, 'Cotisation ajoutée avec succès!')
            return redirect('gestion:adherent_detail', pk=adherent.pk)
    else:
        form = CotisationForm()
    return render(request, 'gestion/detail_adherent.html', {'adherent': adherent, 'form': form})

@login_required
def adherent_create(request):
    if request.method == 'POST':
        form = AdherentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('gestion:adherent_list')
    else:
        form = AdherentForm()
    return render(request, 'gestion/adherent_form.html', {'form': form})

@login_required
def adherent_update(request, pk):
    adherent = get_object_or_404(Adherent, pk=pk)
    if request.method == 'POST':
        form = AdherentForm(request.POST, instance=adherent)
        if form.is_valid():
            form.save()
            return redirect('gestion:adherent_detail', pk=adherent.pk)
    else:
        form = AdherentForm(instance=adherent)
    return render(request, 'gestion/adherent_form.html', {'form': form})

def user_register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Votre compte a été créé avec succès!')
            return redirect('gestion:adherent_list')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/signup.html', {'form': form})
