from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Adherent, Cotisation

class AdherentForm(forms.ModelForm):
    class Meta:
        model = Adherent
        fields = ['nom', 'prenom', 'date_naissance', 'numero_securite_sociale']
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
        }

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class CotisationForm(forms.ModelForm):
    class Meta:
        model = Cotisation
        fields = ['montant', 'date_versement']
        widgets = {
            'date_versement': forms.DateInput(attrs={'type': 'date'}),
        }
