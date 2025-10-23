from django.db import models
from django.urls import reverse

class Adherent(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return f"{self.nom} {self.prenom}"

    def get_absolute_url(self):
        return reverse('gestion:adherent_detail', args=[self.pk])

class Cotisation(models.Model):
    adherent = models.ForeignKey('Adherent', on_delete=models.CASCADE, related_name='cotisations')
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_paiement = models.DateField()

    def __str__(self):
        return f"Cotisation de {self.adherent} - {self.montant} €"

    def get_absolute_url(self):
        return reverse('gestion:cotisation_detail', args=[self.pk])