from django.urls import path
from . import views

app_name = 'gestion'

urlpatterns = [
    path('cotisations/', views.cotisation_list, name='cotisation_list'),
]